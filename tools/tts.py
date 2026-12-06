"""สร้างไฟล์เสียงภาษาไทยด้วย Azure AI Speech (REST API)

อ่านค่า AZURE_SPEECH_KEY และ AZURE_SPEECH_REGION จากไฟล์ .env ที่รากโปรเจกต์
ใช้ได้ทั้งแบบ import (ฟังก์ชัน synthesize) และรันจากเทอร์มินัล:

    python tools/tts.py "ข้อความ" output.mp3
    python tools/tts.py --voices
"""

import json
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VOICE = "th-TH-PremwadeeNeural"


def load_env():
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env["AZURE_SPEECH_KEY"], env["AZURE_SPEECH_REGION"]


def list_voices(locale="th-TH"):
    key, region = load_env()
    req = urllib.request.Request(
        f"https://{region}.tts.speech.microsoft.com/cognitiveservices/voices/list",
        headers={"Ocp-Apim-Subscription-Key": key},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        voices = json.load(r)
    return [v for v in voices if v["Locale"] == locale]


def synthesize(text_or_ssml_body, out_path, voice=DEFAULT_VOICE, rate="0%", ssml=None):
    """text_or_ssml_body: ข้อความธรรมดา หรือ SSML ส่วนใน <voice>
    ssml=None: ถือเป็น SSML ถ้าขึ้นต้นด้วย '<' / True หรือ False: กำหนดเอง
    เสียงที่ไม่ใช่เสียงไทย (เช่น en-US-Andrew:DragonHDLatestNeural) จะถูกสั่งให้พูดภาษาไทยด้วย <lang>"""
    key, region = load_env()
    body = text_or_ssml_body
    if ssml is None:
        ssml = body.lstrip().startswith("<")
    if not ssml:
        body = escape(body)
    if not voice.startswith("th-TH-") and "<lang" not in body:   # มี <lang> มาเองแล้ว (ไทยปนอังกฤษ) ก็ไม่ครอบซ้ำ
        body = f'<lang xml:lang="th-TH">{body}</lang>'
    ssml = (
        '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="th-TH">'
        f'<voice name="{voice}"><prosody rate="{rate}">{body}</prosody></voice></speak>'
    )
    req = urllib.request.Request(
        f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1",
        data=ssml.encode("utf-8"),
        headers={
            "Ocp-Apim-Subscription-Key": key,
            "Content-Type": "application/ssml+xml",
            "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
            "User-Agent": "lesson-tts",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        Path(out_path).write_bytes(r.read())
    return out_path


if __name__ == "__main__":
    if sys.argv[1:2] == ["--voices"]:
        for v in list_voices():
            print(v["ShortName"], v["Gender"], v.get("VoiceType", ""))
    else:
        synthesize(sys.argv[1], sys.argv[2])
        print("saved", sys.argv[2])
