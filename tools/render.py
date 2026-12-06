"""แปลงไฟล์ HTML เป็น PDF และ PNG ด้วยเบราว์เซอร์ Edge/Chrome แบบ headless

    python tools/render.py slides 00-getting-started    # สไลด์ -> PDF + PNG ทีละหน้า (build/)
    python tools/render.py image 00-getting-started     # รูปสรุป 1080x1350 -> images/
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]
BROWSER = next(b for b in BROWSERS if Path(b).exists())


def _run(args, tries=3):
    for attempt in range(tries):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            try:
                subprocess.run(
                    [BROWSER, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                     "--no-first-run", f"--user-data-dir={profile}",
                     "--virtual-time-budget=3000", *args],
                    check=True, capture_output=True, timeout=45,
                )
                return
            except subprocess.TimeoutExpired:
                # บางครั้งเบราว์เซอร์ค้าง ให้ลองใหม่
                if attempt == tries - 1:
                    raise


def pdf(html: Path, out: Path):
    out.parent.mkdir(parents=True, exist_ok=True)
    _run([f"--print-to-pdf={out}", "--no-pdf-header-footer", html.as_uri()])


def png(html: Path, out: Path, w: int, h: int, query: str = ""):
    out.parent.mkdir(parents=True, exist_ok=True)
    _run([f"--screenshot={out}", f"--window-size={w},{h}",
          "--force-device-scale-factor=1", html.as_uri() + query])


def count_slides(html: Path) -> int:
    return len(re.findall(r'<section class="slide', html.read_text(encoding="utf-8")))


def build_slides(lesson: str):
    html = ROOT / "slides" / lesson / "slides.html"
    pdf(html, ROOT / "slides" / f"{lesson}.pdf")
    n = count_slides(html)
    for i in range(1, n + 1):
        png(html, ROOT / "build" / lesson / "frames" / f"{i:02d}.png", 1920, 1080, f"?s={i}")
    print(f"slides: {n} pages -> slides/{lesson}.pdf, build/{lesson}/frames/")


def build_image(lesson: str):
    html = ROOT / "images" / "src" / f"{lesson}.html"
    out = ROOT / "images" / f"{lesson}.png"
    png(html, out, 1080, 1350)
    print(f"image -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    kind, lesson = sys.argv[1], sys.argv[2]
    {"slides": build_slides, "image": build_image}[kind](lesson)
