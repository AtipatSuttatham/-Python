"""สร้างไฟล์เสียงภาษาไทยด้วย Gemini TTS (Google AI Studio, Interactions API)

อ่านค่า GEMINI_API_KEY จากไฟล์ .env ที่รากโปรเจกต์
ใช้ได้ทั้งแบบ import (ฟังก์ชัน synthesize) และรันจากเทอร์มินัล:

    py tools/tts_gemini.py "ข้อความ" output.wav

ผลลัพธ์เป็น WAV 24 kHz mono 16-bit
น้ำเสียงกำหนดด้วย STYLE (ส่งแยกจากข้อความ จึงไม่ถูกอ่านออกเสียง)

ใช้ tier ฟรี: จำกัด 10 ครั้งต่อวัน (ตรวจเมื่อ 6 ธ.ค. 2026) ถ้าโดนจำกัดชั่วคราว (HTTP 429) จะรอแล้วลองใหม่เอง
ถ้าโควตาของวันหมด จะหยุดพร้อมบอกเวลาที่ต้องรอ
และ Google อาจนำข้อความที่ส่งไปใช้ปรับปรุงบริการ ห้ามส่งข้อมูลส่วนบุคคล
"""

import base64
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = "gemini-3.8-flash-tts"          # รุ่นเดียวที่รองรับภาษาไทย
DEFAULT_VOICE = "Achird"
DEFAULT_STYLE = ("พูดเป็นธรรมชาติเหมือนคุยกับเพื่อนหรือรุ่นน้อง จังหวะการพูดปกติ ไม่ช้าเกินไป "
                 "ไม่ลากเสียง น้ำเสียงเป็นกันเอง อบอุ่น ฟังสบาย แต่ยังพูดชัดเจน")
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MAX_TRIES = 6
MAX_WAIT = 120          # วินาที: ถ้า API บอกให้รอนานกว่านี้ (โควตารายวันหมด) ให้หยุดแทนการรอ


def load_key():
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            if k.strip() == "GEMINI_API_KEY":
                return v.strip().strip('"')
    sys.exit("ไม่พบ GEMINI_API_KEY ในไฟล์ .env")


def _audio(o):
    """หาเสียง (base64) ในผลลัพธ์ ปกติอยู่ที่ steps[].content[].data"""
    if isinstance(o, dict):
        if o.get("type") == "audio" and isinstance(o.get("data"), str):
            return o["data"]
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            found = _audio(v)
            if found:
                return found
    return None


def synthesize(text, out_path, voice=DEFAULT_VOICE, style=DEFAULT_STYLE):
    body = {
        "model": MODEL,
        "input": [{"type": "user_input", "content": [{
            "type": "text", "text": text,
            "annotations": [{"type": "speech_metadata", "style": style}],
        }]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }
    req = urllib.request.Request(URL, data=json.dumps(body).encode("utf-8"), headers={
        "Content-Type": "application/json", "x-goog-api-key": load_key()})
    for attempt in range(1, MAX_TRIES + 1):
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                resp = json.load(r)
            break
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:500]
            retry_after = int(e.headers.get("Retry-After") or 0)
            if e.code == 429 and retry_after > MAX_WAIT:   # โควตารายวันหมด: หยุดเลย ไม่รอเป็นชั่วโมง
                sys.exit(f"Gemini TTS: โควตาหมด ต้องรออีก {retry_after // 3600} ชม. {retry_after % 3600 // 60} นาที\n"
                         f"  {detail}\n  เสียงที่สร้างแล้วอยู่ในแคช รันใหม่หลังครบเวลา จะทำต่อจากเดิม")
            if e.code not in (429, 500, 502, 503, 504) or attempt == MAX_TRIES:
                hint = ("\n  (โควตา tier ฟรีอาจหมดสำหรับวันนี้ เสียงที่สร้างแล้วอยู่ในแคช รันใหม่พรุ่งนี้จะทำต่อจากเดิม)"
                        if e.code == 429 else "")
                sys.exit(f"Gemini TTS HTTP {e.code}: {detail}{hint}")
            wait = retry_after or min(10 * 2 ** (attempt - 1), 120)
            print(f"    Gemini TTS HTTP {e.code} — รอ {wait} วินาทีแล้วลองใหม่ ({attempt}/{MAX_TRIES - 1})", flush=True)
            time.sleep(wait)
        except TimeoutError:   # ไม่ลองซ้ำเอง เพราะคำขอที่ค้างอาจถูกนับโควตาไปแล้ว
            sys.exit("Gemini TTS: รอเสียงนานเกิน 10 นาที ลองรันใหม่ภายหลัง")
        except urllib.error.URLError as e:
            if attempt == MAX_TRIES:
                sys.exit(f"Gemini TTS เชื่อมต่อไม่ได้: {e}")
            time.sleep(5 * attempt)

    data = _audio(resp)
    if not data:
        sys.exit(f"Gemini TTS ไม่ส่งเสียงกลับมา (keys: {', '.join(resp)})")
    wav = base64.b64decode(data)
    if wav[:4] != b"RIFF":
        sys.exit("Gemini TTS ส่งเสียงกลับมาในรูปแบบที่ไม่ใช่ WAV")
    Path(out_path).write_bytes(wav)
    return out_path


if __name__ == "__main__":
    synthesize(sys.argv[1], sys.argv[2])
    print("saved", sys.argv[2])
