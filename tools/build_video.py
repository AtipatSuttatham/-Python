"""สร้างวิดีโอสอนจากภาพสไลด์ + บทพูด (เสียง Azure) + ซับไตเติล .srt

    python tools/build_video.py 00-getting-started 1        # วิดีโอที่ 1 (สอนเต็มบท)
    python tools/build_video.py 00-getting-started 2        # วิดีโอที่ 2 (สรุป <= 5 นาที)

ต้องรัน `python tools/render.py slides <บท>` ก่อน เพื่อให้มีภาพใน build/<บท>/frames/
ผลลัพธ์: videos/<บท>/video-N.mp4 (ไม่ขึ้น git) และ videos/<บท>/video-N.srt
"""

import hashlib
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xml.sax.saxutils import escape  # noqa: E402

from tts import synthesize  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VOICE = "en-US-Andrew:DragonHDLatestNeural"   # เสียง HD พูดหลายภาษา สั่งให้พูดไทยใน tts.py
RATE = {"1": "0%", "2": "0%"}
PAUSE_MS = 300   # ช่วงหยุดตรงช่องว่างระหว่างวลีในบทพูด (ผู้จัดทำเลือก 6 ธ.ค. 2026)
MAX_SECONDS = {"2": 300}
LEAD_IN, GAP_LINE, GAP_SLIDE, TAIL = 0.8, 0.30, 0.90, 1.5
SR = 24000

# คำที่ต้องปรับให้เสียงอ่านถูก (ใช้เฉพาะตอนสร้างเสียง ซับไตเติลยังแสดงตามบทพูด)
# เขียนคำอ่านเป็นภาษาไทย หรือใส่ {en:...} ให้อ่านเป็นภาษาอังกฤษ
# คำอังกฤษที่ไม่อยู่ในตารางนี้ จะถูกอ่านเป็นภาษาอังกฤษตามที่เขียนอยู่แล้ว (ดู to_ssml)
# ห้ามเขียนคำอังกฤษเป็นตัวอักษรไทย เช่น "ไพธอน" เพราะเสียง Andrew จะอ่านเป็น "ไพ-ทะ-นอน"
PRONOUNCE = [
    (r"python\.org/downloads", "{en:python dot org slash downloads}"),
    (r"Add python\.exe to PATH", "{en:Add python dot exe to PATH}"),
    (r"about_me\.py", "{en:about me dot P Y}"),
    (r"hello\.py", "{en:hello dot P Y}"),
    (r"\.pkg", "{en:dot P K G}"),
    (r"\.py", "{en:dot P Y}"),
    (r"3\.13\.7", "สาม จุด สิบสาม จุด เจ็ด"),
    (r"3\.12", "สาม จุด สิบสอง"),
    (r"(?<!\d)12000(?!\d)", "หนึ่งหมื่นสองพัน"),
    (r"(?<!\d)9000(?!\d)", "เก้าพัน"),
    (r"176\.36", "หนึ่งร้อยเจ็ดสิบหก จุด สามหก"),
    (r"(?<!\d)045(?!\d)", "ศูนย์ สี่ ห้า"),
    (r"120\.0", "หนึ่งร้อยยี่สิบ จุด ศูนย์"),
    (r"25\.0", "ยี่สิบห้า จุด ศูนย์"),
    (r"299\.5", "สองร้อยเก้าสิบเก้า จุด ห้า"),
    (r"45\.0", "สี่สิบห้า จุด ศูนย์"),
    (r"3\.4", "สาม จุด สี่"),
    (r"3\.5", "สาม จุด ห้า"),
    (r"3\.9", "สาม จุด เก้า"),
    (r"5\.0", "ห้า จุด ศูนย์"),
    (r"0\.25", "ศูนย์ จุด สอง ห้า"),
    (r"0\.1", "ศูนย์ จุด หนึ่ง"),
    (r"0\.2", "ศูนย์ จุด สอง"),
    (r"0\.5", "ศูนย์ จุด ห้า"),
    (r"(?<![A-Za-z])str(?![A-Za-z])", "{en:string}"),
    (r"204101", "สอง ศูนย์ สี่ หนึ่ง ศูนย์ หนึ่ง"),
    (r"exit\(\)", "{en:exit} วงเล็บเปิดปิด"),
    (r"(?i)python3", "{en:python three}"),
    (r"SyntaxError", "{en:syntax error}"),
    (r"NameError", "{en:name error}"),
    (r"TypeError", "{en:type error}"),
    (r"ZeroDivisionError", "{en:zero division error}"),
    (r"ValueError", "{en:value error}"),
    (r"IndexError", "{en:index error}"),
    (r"KeyError", "{en:key error}"),
    (r"UnboundLocalError", "{en:unbound local error}"),
    (r"FileNotFoundError", "{en:file not found error}"),
    (r"(?<![A-Za-z])randint(?![A-Za-z])", "{en:rand int}"),
    (r"(?<![A-Za-z])timedelta(?![A-Za-z])", "{en:time delta}"),
    (r"(?<![A-Za-z])OOP(?![A-Za-z])", "{en:O O P}"),
    (r"(?<![A-Za-z])LATTE(?![A-Za-z])", "{en:latte}"),
    (r"2\.01", "สอง จุด ศูนย์ หนึ่ง"),
    (r"2\.3", "สอง จุด สาม"),
    (r"7\.0", "เจ็ด จุด ศูนย์"),
    (r"UTF-8", "{en:U T F eight}"),
    (r"\.txt", "{en:dot T X T}"),
    (r"file\.read", "{en:file dot read}"),
    (r"(?<![A-Za-z])readlines(?![A-Za-z])", "{en:read lines}"),
    (r"IndentationError", "{en:indentation error}"),
    (r"(?<![A-Za-z])elif(?![A-Za-z])", "{en:el if}"),
    (r"AttributeError", "{en:attribute error}"),
    (r"macOS", "{en:mac O S}"),
    (r"Ctrl Alt T", "{en:control alt T}"),
    (r"Ctrl", "{en:control}"),
    (r"Cmd", "{en:command}"),
    (r"F5", "{en:F five}"),
    (r"IDLE", "{en:idle}"),
    (r"(?<![A-Za-z])ls(?![A-Za-z])", "{en:L S}"),
    (r"(?<![A-Za-z])cd(?![A-Za-z])", "{en:C D}"),
    (r"(?<![A-Za-z.])py(?![A-Za-z])", "{en:P Y}"),
]


def find_ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import os
    pkgs = Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "WinGet" / "Packages"
    return str(next(pkgs.glob("Gyan.FFmpeg*/**/bin/ffmpeg.exe")))


FFMPEG = find_ffmpeg()


NBSP = " "              # ช่องว่างที่ไม่ใส่ช่วงหยุด
OPEN, CLOSE = "", ""  # ครอบคำอ่านภาษาไทยจาก PRONOUNCE ไว้ชั่วคราว
EN_OPEN, EN_CLOSE = "", ""  # ครอบช่วงที่ต้องอ่านเป็นภาษาอังกฤษ
LATIN_RUN = re.compile(r"[A-Za-z][A-Za-z0-9_.'-]*(?: +[A-Za-z0-9][A-Za-z0-9_.'-]*)*")


def spoken(text):
    """แทนคำจาก PRONOUNCE แล้วครอบคำอังกฤษทุกช่วงด้วย EN_OPEN/EN_CLOSE"""
    for pat, rep in PRONOUNCE:
        rep = re.sub(r"\{en:([^}]*)\}", lambda m: EN_OPEN + m.group(1).replace(" ", NBSP) + EN_CLOSE, rep)
        rep = re.sub(r" (?![^]*)", NBSP, rep)   # ช่องว่างในคำอ่านภาษาไทยก็ไม่หยุด
        text = re.sub(pat, lambda m, r=rep: OPEN + r + CLOSE, text)
    # คำอังกฤษที่เหลือ (นอกช่วงที่ครอบแล้ว) ให้อ่านเป็นภาษาอังกฤษ
    out = []
    for i, chunk in enumerate(re.split(r"([^]*)", text)):
        out.append(chunk if i % 2 else LATIN_RUN.sub(lambda m: EN_OPEN + m.group(0) + EN_CLOSE, chunk))
    return "".join(out)


def to_ssml(text):
    """SSML ส่วนใน <voice>: ภาษาไทยใน <lang th-TH> คำอังกฤษใน <lang en-US>
    ใส่ <break> ตรงช่องว่างระหว่างวลีภาษาไทยเท่านั้น
    ไม่ใส่ตรง: ช่องว่างรอบคำอังกฤษ/ตัวเลข/คำอ่านจาก PRONOUNCE, ในคำอ่านเอง และใน "ค่อย ๆ" """
    latin = r"-A-Za-z0-9()\[\]\"'.,:_/\-"
    text = re.sub(rf"(?<=[{latin}]) +| +(?=[{latin}])", NBSP, text)
    text = text.replace(OPEN, "").replace(CLOSE, "")
    brk = ""
    text = re.sub(r"(?<!ๆ) +(?!ๆ)", brk, text)
    # ศัพท์ที่เขียนไทยแต่อ่านอังกฤษ เช่น "ลูป" อ่านว่า loop แทนตรงนี้ (ไม่ใช่ใน PRONOUNCE) เพื่อคงจังหวะหยุดรอบคำไว้
    for th, en in (("ลูป", "loop"), ("ลิสต์", "list"), ("ทูเพิล", "tuple"),
                   ("ดิกชันนารี", "dictionary"), ("เซ็ต", "set")):
        text = text.replace(th, EN_OPEN + en + EN_CLOSE)
    segs = []
    for i, chunk in enumerate(re.split(r"([^]*)", text)):
        if not chunk.strip(NBSP + " "):
            if chunk:
                segs.append((None, chunk))
            continue
        segs.append(("en-US" if i % 2 else "th-TH", chunk))
    ssml = ""
    for lang, chunk in segs:
        body = escape(chunk.replace(NBSP, " ")).replace(brk, f'<break time="{PAUSE_MS}ms"/>')
        if lang == "en-US":
            body = body.replace("_", " ")   # latte_price อ่านว่า latte price
        ssml += body if lang is None else f'<lang xml:lang="{lang}">{body}</lang>'
    return ssml


def parse_script(path):
    segments, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("<!--") or line.startswith("# "):
            continue
        m = re.match(r"^##\s+(\d+)$", line)
        if m:
            cur = (int(m.group(1)), [])
            segments.append(cur)
        elif cur:
            cur[1].append(line)
    return segments


def tts_wav(text, rate):
    cache = ROOT / "build" / "tts-cache"
    cache.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(f"{VOICE}|{rate}|{text}".encode()).hexdigest()[:16]
    wav = cache / f"{key}.wav"
    if not wav.exists():
        mp3 = cache / f"{key}.mp3"
        synthesize(text, mp3, voice=VOICE, rate=rate, ssml=True)
        subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(mp3),
                        "-ac", "1", "-ar", str(SR), "-sample_fmt", "s16", str(wav)], check=True)
        mp3.unlink()
    with wave.open(str(wav)) as w:
        return w.readframes(w.getnframes())


def silence(sec):
    return b"\x00\x00" * int(SR * sec)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build(lesson, n):
    out_dir = ROOT / "videos" / lesson
    frames = ROOT / "build" / lesson / "frames"
    work = ROOT / "build" / lesson / f"video-{n}"
    work.mkdir(parents=True, exist_ok=True)
    segments = parse_script(out_dir / f"script-{n}.md")

    audio, subs, slides = bytearray(silence(LEAD_IN)), [], []
    t = LEAD_IN
    for i, (slide, lines) in enumerate(segments):
        start = 0.0 if i == 0 else t
        for j, line in enumerate(lines):
            pcm = tts_wav(to_ssml(spoken(line)), RATE[n])
            dur = len(pcm) / 2 / SR
            subs.append((t, t + dur, line))
            audio += pcm
            t += dur
            gap = GAP_LINE if j < len(lines) - 1 else (GAP_SLIDE if i < len(segments) - 1 else TAIL)
            audio += silence(gap)
            t += gap
        slides.append((slide, t - start))
        print(f"  slide {slide:2d}: {t - start:6.1f}s")

    wav_path = work / "audio.wav"
    with wave.open(str(wav_path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(bytes(audio))

    concat = work / "frames.txt"
    lines = []
    for slide, dur in slides:
        lines += [f"file '{(frames / f'{slide:02d}.png').as_posix()}'", f"duration {dur:.3f}"]
    lines.append(f"file '{(frames / f'{slides[-1][0]:02d}.png').as_posix()}'")
    concat.write_text("\n".join(lines) + "\n", encoding="utf-8")

    srt = out_dir / f"video-{n}.srt"
    srt.write_text("\n".join(
        f"{k}\n{srt_time(a)} --> {srt_time(b)}\n{text}\n" for k, (a, b, text) in enumerate(subs, 1)
    ), encoding="utf-8")

    mp4 = out_dir / f"video-{n}.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error",
                    "-f", "concat", "-safe", "0", "-i", str(concat), "-i", str(wav_path),
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium",
                    "-tune", "stillimage", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", str(mp4)], check=True)

    total = t
    print(f"video-{n}: {int(total // 60)}:{total % 60:04.1f} -> {mp4.relative_to(ROOT)}")
    limit = MAX_SECONDS.get(n)
    if limit and total > limit:
        sys.exit(f"ERROR: video-{n} ยาว {total:.0f}s เกินกำหนด {limit}s — ต้องตัดบทพูดให้สั้นลง")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
