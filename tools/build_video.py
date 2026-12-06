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
from tts import synthesize  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VOICE = "th-TH-NiwatNeural"
RATE = {"1": "-5%", "2": "0%"}
MAX_SECONDS = {"2": 300}
LEAD_IN, GAP_LINE, GAP_SLIDE, TAIL = 0.8, 0.30, 0.90, 1.5
SR = 24000

# คำที่ต้องปรับให้เสียงอ่านถูก (ใช้เฉพาะตอนสร้างเสียง ซับไตเติลยังแสดงตามบทพูด)
PRONOUNCE = [
    (r"python\.org/downloads", "ไพธอน ดอท โอ อาร์ จี ทับ ดาวน์โหลดส์"),
    (r"Add python\.exe to PATH", "แอด ไพธอน ดอท อีเอ็กซ์อี ทู พาธ"),
    (r"Add to PATH", "แอด ทู พาธ"),
    (r"about_me\.py", "อะเบาต์ มี ดอท พีวาย"),
    (r"hello\.py", "เฮลโล ดอท พีวาย"),
    (r"\.pkg", "ดอท พีเคจี"),
    (r"\.py", "ดอท พีวาย"),
    (r"3\.13\.7", "สาม จุด สิบสาม จุด เจ็ด"),
    (r"3\.12", "สาม จุด สิบสอง"),
    (r"25\.0", "ยี่สิบห้า จุด ศูนย์"),
    (r"204101", "สอง ศูนย์ สี่ หนึ่ง ศูนย์ หนึ่ง"),
    (r"exit\(\)", "เอ็กซิต วงเล็บเปิดปิด"),
    (r"(?i)python3", "ไพธอน สาม"),
    (r"(?i)python", "ไพธอน"),
    (r"SyntaxError", "ซินแท็กซ์ เออเร่อร์"),
    (r"NameError", "เนม เออเร่อร์"),
    (r"(?i)\berror\b", "เออเร่อร์"),
    (r"IDLE", "ไอเดิล"),
    (r"VS Code", "วีเอส โค้ด"),
    (r"PowerShell", "พาวเวอร์เชลล์"),
    (r"macOS", "แมคโอเอส"),
    (r"Linux", "ลินุกซ์"),
    (r"Windows", "วินโดวส์"),
    (r"Ctrl Alt T", "คอนโทรล ออลต์ ที"),
    (r"Cmd", "คอมมานด์"),
    (r"F5", "เอฟห้า"),
    (r"(?<![A-Za-z])cd(?![A-Za-z])", "ซีดี"),
    (r"(?<![A-Za-z.])py(?![A-Za-z])", "พีวาย"),
    (r"print", "พรินต์"),
]


def find_ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import os
    pkgs = Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "WinGet" / "Packages"
    return str(next(pkgs.glob("Gyan.FFmpeg*/**/bin/ffmpeg.exe")))


FFMPEG = find_ffmpeg()


def spoken(text):
    for pat, rep in PRONOUNCE:
        text = re.sub(pat, rep, text)
    return text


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
        synthesize(text, mp3, voice=VOICE, rate=rate)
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
            pcm = tts_wav(spoken(line), RATE[n])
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
