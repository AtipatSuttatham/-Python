"""สร้างใบแบบฝึกหัด PDF (A4) จาก worksheets/src/*.md

    py tools/build_worksheet.py 10-functions      # บทเดียว
    py tools/build_worksheet.py all               # ทุกบท

ชื่อข้อ ระดับ และโค้ดโจทย์ดึงจาก exercises/ ส่วนตัวอย่างการแสดงผลได้จากการรันโค้ดใน solutions/ จริง
รูปแบบต้นฉบับอธิบายไว้ใน docs/worksheets.md
"""

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import render

ROOT = render.ROOT
SRC = ROOT / "worksheets" / "src"
WORK = ROOT / "build" / "worksheets"
LEVELS = {"ง่าย": 1, "ปานกลาง": 2, "ท้าทาย": 3}

# ใส่ก่อนโปรแกรมเริ่ม: ให้ input() แสดงสิ่งที่พิมพ์ (คั่นด้วย \x01 \x02) และตรึงวันที่กับการสุ่มเมื่อสั่ง
HOOK = '''
import atexit, builtins, os, sys
def _input(prompt=""):
    line = sys.stdin.readline()
    if not line:
        raise EOFError("input ไม่พอ")
    line = line.rstrip("\\n")
    print(f"{prompt}\\x01{line}\\x02")
    return line
builtins.input = _input
atexit.register(lambda: sys.stdin.read() and print("\\x03"))
if os.environ.get("WS_SEED"):
    import random
    random.seed(int(os.environ["WS_SEED"]))
if os.environ.get("WS_SECRET"):
    import random
    random.randint = lambda a, b: int(os.environ["WS_SECRET"])
if os.environ.get("WS_DATE"):
    import datetime
    class _Date(datetime.date):
        @classmethod
        def today(cls):
            return cls.fromisoformat(os.environ["WS_DATE"])
    datetime.date = _Date
'''


def run(code, name, typed, folder, env):
    (folder / name).write_text(code, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-X", "utf8", name], cwd=folder, input="".join(f"{t}\n" for t in typed),
        capture_output=True, text=True, encoding="utf-8", timeout=20,
        env={**os.environ, "PYTHONPATH": str(WORK / "hook"), "PYTHONDONTWRITEBYTECODE": "1", **env})
    error = result.stderr.replace(str(folder) + os.sep, "").rstrip()
    if "\x03" in result.stdout or "EOFError" in error:
        raise SystemExit(f"{name}: จำนวน input ไม่พอดีกับโปรแกรม {typed}\n{error}")
    return result.stdout, error


def inline(text):
    parts = re.split(r"(`[^`]+`)", text)
    for i, part in enumerate(parts):
        if part.startswith("`") and len(part) > 2:
            parts[i] = f"<code>{html.escape(part[1:-1])}</code>"
        else:
            parts[i] = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(part, quote=False))
    return "".join(parts)


def screen(stdout, error="", label=""):
    text = html.escape(stdout.rstrip("\n"), quote=False)
    text = text.replace("\x01\x02", '<span class="key">Enter</span>').replace("\x01", "<mark>").replace("\x02", "</mark>")
    if error:
        text += ("\n" if text else "") + f'<span class="err">{html.escape(error, quote=False)}</span>'
    head = f'<span class="lab">{inline(label)}</span>' if label else ""
    return f'<div class="out">{head}{text}</div>'


def source(code):
    rows = "".join(f'<div data-n="{i}">{html.escape(line, quote=False)}</div>' for i, line in enumerate(code.splitlines(), 1))
    return f'<div class="src">{rows}</div>'


class Sheet:
    def __init__(self, lesson):
        self.lesson, self.num = lesson, lesson[:2]
        text = (ROOT / "exercises" / f"{lesson}.md").read_text(encoding="utf-8")
        self.title = re.search(r"^# แบบฝึกหัด บทที่ \d+: (.+)$", text, re.M)[1]
        self.tasks = {}
        for part in re.split(r"(?m)^## (?=ข้อ )", text)[1:]:
            n, level, name = re.match(r"ข้อ (\d) \((.+?)\): (.+)", part).groups()
            code = re.search(r"(?ms)^```python\n(.*?)^```", part)
            self.tasks[n] = (name, level, code and code[1])
        self.log = []           # ข้อความบนจอของทุกตัวอย่าง ใช้ตรวจเทียบกับ exercises/
        self.data = {}
        self.folder = None

    def fresh(self):
        self.folder = Path(tempfile.mkdtemp(dir=WORK))

    def solution(self, name):
        return (ROOT / "solutions" / self.num / name).read_text(encoding="utf-8")

    def case(self, kind, name, body):
        opts, lines = {"set": [], "sub": [], "show": []}, body
        while lines and lines[0].startswith("@"):
            key, _, value = lines.pop(0)[1:].partition(" ")
            if key in ("set", "sub", "show"):
                opts[key].append(value)
            else:
                opts[key] = value
        if kind == "show":
            shown = screen("\n".join(lines).replace("[[", "\x01").replace("]]", "\x02"))
        else:
            if kind == "first":
                code = self.tasks[self.task][2]
            else:
                code = self.solution(name)
            for item in opts["set"]:
                var = item.split(" = ")[0]
                code, n = re.subn(rf"(?m)^{var} = .*$", lambda _: item, code, count=1)
                if n != 1:
                    raise SystemExit(f"{name}: ไม่พบตัวแปร {var}")
            for item in opts["sub"]:
                old, new = item.split(" => ")
                if old not in code:
                    raise SystemExit(f"{name}: ไม่พบ {old}")
                code = code.replace(old, new)
            typed, extra = lines, ""
            if kind == "class":     # ใช้คลาสจากเฉลย แล้วต่อด้วยโค้ดทดสอบที่แสดงให้ผู้เรียนเห็น
                test = "\n".join(lines)
                code, typed = re.match(r"(?s).*?\nclass .*?\n\n\n", code)[0] + test, []
                extra = f'<div class="out">{html.escape(test, quote=False)}</div>'
            if "keep" not in opts or self.folder is None:
                self.fresh()
            if "data" in opts:
                for file, text in self.data.items():
                    (self.folder / file).write_text(text, encoding="utf-8")
            env = {f"WS_{k.upper()}": opts[k] for k in ("seed", "secret", "date") if k in opts}
            out, error = run(code, name, typed, self.folder, env)
            if bool(error) != (kind == "first" or "error" in opts) and "noerror" not in opts:
                raise SystemExit(f"{self.lesson} {name}: ผลไม่เป็นตามที่ตั้งใจ\n{out}\n{error}")
            if not out.strip() and not error:
                raise SystemExit(f"{self.lesson} {name}: ไม่มีผลลัพธ์")
            self.log.append(re.sub("[\x01\x02]", "", out))
            shown = extra + screen(out, error, "ผลลัพธ์" if extra else "")
            for file in opts["show"]:
                shown += screen((self.folder / file).read_text(encoding="utf-8"), label=f"ในไฟล์ `{file}` หลังรัน")
        sets = "".join(f"<code>{html.escape(s)}</code>" for s in opts["set"])
        sets = f'<div class="set">{sets}</div>' if sets else ""
        why = f'<div class="w">{inline(opts["why"])}</div>' if "why" in opts else ""
        return f'<div class="case"><div><div class="t">{inline(opts["title"])}</div>{sets}{why}</div><div>{shown}</div></div>'

    def fence(self, info, body):
        kind, _, name = info.partition(" ")
        if kind in ("case", "first", "class", "show"):
            return self.case(kind, name, body)
        if kind == "demo":
            self.fresh()
            out, error = run("\n".join(body), "demo.py", [], self.folder, {})
            long = " long" if max(map(len, body)) > 44 else ""
            return (f'<div class="demo{long}"><div class="in">{html.escape(chr(10).join(body), quote=False)}</div>'
                    f"{screen(out, error.splitlines()[-1] if error else '')}</div>")
        if kind == "repl":
            text = "\n".join(f">>> \x01{line}\x02\n{eval(line)!r}" for line in body)
            return screen(text)
        if kind == "file":
            self.data[name] = "\n".join(body) + "\n"
            return screen(self.data[name], label=f"`{name}` ก่อนรัน")
        if kind == "code":
            return source(self.tasks[self.task][2])
        if kind == "blank":
            return '<div class="blank">' + "".join(f"<span>{inline(line)}</span>" for line in body) + "</div>"
        raise SystemExit(f"ไม่รู้จักบล็อก {info}")

    def heading(self):
        name, level, _ = self.tasks[self.task]
        boxes = "".join(f'<i class="{"f" if i < LEVELS[level] else ""}"></i>' for i in range(3))
        new = "" if self.task == "1" else " newpage"
        return (f'<div class="task keep{new}"><span class="no">{self.task}</span><h2>{inline(name)}</h2>'
                f'<span class="level">{boxes}<b>{level}</b></span></div>')

    def blocks(self):
        lines = (SRC / f"{self.lesson}.md").read_text(encoding="utf-8").splitlines()
        i = 0
        while i < len(lines):
            line = lines[i]
            i += 1
            if not line.strip():
                continue
            if line.startswith("```"):
                end = lines.index("```", i)
                yield self.fence(line[3:], lines[i:end])
                i = end + 1
            elif line.startswith("## "):
                self.task = line[3:]
                self.data = {}
                yield self.heading()
            elif line.startswith("### "):
                yield f"<h3>{inline(line[4:])}</h3>"
            elif line.startswith("|"):
                rows = [line]
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append(lines[i])
                    i += 1
                cells = [[c.strip() for c in row.strip("|").split("|")] for row in rows if not row.startswith("|---")]
                head = "".join(f"<th>{inline(c)}</th>" for c in cells[0])
                body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in cells[1:])
                fill = ' class="fill"' if any(c == "" for row in cells[1:] for c in row) else ""
                yield f"<table{fill}><tr>{head}</tr>{body}</table>"
            elif re.match(r"- |\d+\. ", line):
                items, tag = [line], "ul" if line.startswith("- ") else "ol"
                while i < len(lines) and re.match(r"- |\d+\. ", lines[i]):
                    items.append(lines[i])
                    i += 1
                yield f"<{tag}>" + "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', x))}</li>" for x in items) + f"</{tag}>"
            else:
                yield f"<p>{inline(line)}</p>"

    def page(self):
        legend = '<p class="legend">ในตัวอย่างการแสดงผล <span class="out" style="padding:0 4px"><mark>ข้อความที่ขีดเหลือง</mark></span> คือสิ่งที่คุณพิมพ์เอง ส่วนที่เหลือคือสิ่งที่โปรแกรมแสดง ทำให้ได้ก่อน แล้วค่อยเปิดเฉลย NOTE</p>'
        content = "\n".join(self.blocks())
        note = "ข้อความ error อาจต่างเล็กน้อยตามเวอร์ชันของ Python" if 'class="err"' in content else ""
        legend = legend.replace("NOTE", note)
        head = (f'<p class="course">แบบฝึกหัดบทที่ {self.num}</p><div class="lesson">{inline(self.title)}</div>'
                f'<div class="fields"><span>ชื่อ</span><span>รหัส</span><span>วันที่</span></div>{legend}')
        end = (f'<div class="end">เฉลยพร้อมคำอธิบาย: solutions/{self.lesson}.md<br>'
               "© 2026 นายอธิภัทร สุตธรรม เนื้อหาเผยแพร่ภายใต้ CC BY 4.0 โค้ดภายใต้ MIT License<br>"
               "สื่อการสอนนี้จัดทำขึ้นโดยอิสระ ไม่มีความเกี่ยวข้องกับ และไม่ได้รับการรับรองจาก Python Software Foundation</div>")
        foot = re.sub(r"<[^>]+>", "", inline(f"แบบฝึกหัดบทที่ {self.num} {self.title}"))
        return ('<!DOCTYPE html><html lang="th"><head><meta charset="utf-8">'
                f'<title>แบบฝึกหัดบทที่ {self.num} {html.escape(self.title.replace("`", ""))}</title>'
                '<link rel="stylesheet" href="../../assets/worksheets/theme.css"></head><body>'
                f'<div id="flow" data-foot="{html.escape(foot)}">{head}{content}{end}</div>'
                '<script src="../../assets/worksheets/paginate.js"></script></body></html>')


def to_pdf(page, out):
    render.pdf(page, out)
    data = out.read_bytes()
    title = re.search(rb"/Title\s*(\(.*?\)|<.*?>)", data)
    for word in ("OVERFLOW", "WIDE"):
        if title and (word.encode() in title[1] or word.encode("utf-16-be").hex().upper().encode() in title[1].upper()):
            raise SystemExit(f"{out.name}: เนื้อหาล้นหน้า ({word})")
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", data))


def prepare():
    (WORK / "hook").mkdir(parents=True, exist_ok=True)
    (WORK / "hook" / "sitecustomize.py").write_text(HOOK, encoding="utf-8")


def cleanup():
    render.cleanup_profiles()
    for p in WORK.glob("tmp*"):
        shutil.rmtree(p, ignore_errors=True)


def build(lesson):
    sheet = Sheet(lesson)
    page = WORK / f"{lesson}.html"
    page.write_text(sheet.page(), encoding="utf-8")
    pages = to_pdf(page, ROOT / "worksheets" / f"{lesson}.pdf")
    print(f"{lesson}: {pages} หน้า ตัวอย่างที่รันจริง {len(sheet.log)} ชุด")
    return sheet, pages


if __name__ == "__main__":
    lessons = sorted(p.stem for p in SRC.glob("*.md")) if sys.argv[1] == "all" else sys.argv[1:]
    prepare()
    try:
        with ThreadPoolExecutor(4) as pool:     # ทำพร้อมกัน 4 บท
            list(pool.map(build, lessons))
    finally:
        cleanup()
