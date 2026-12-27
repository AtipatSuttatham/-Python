"""สร้างแบบทดสอบ 10 ข้อ (ปรนัย ถูกผิด จับคู่) และเฉลย เป็น PDF จาก quizzes/src/*.md

    py tools/build_quiz.py 03-operators     # บทเดียว
    py tools/build_quiz.py all              # ทุกบท

รันโค้ดในข้อสอบจริงเพื่อตรวจเฉลย ถ้าเฉลยไม่ตรงจะหยุด
รูปแบบต้นฉบับอธิบายไว้ใน docs/worksheets.md
"""

import datetime
import html
import math
import random
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import build_worksheet as sheet
from build_worksheet import ROOT, WORK, inline

SRC = ROOT / "quizzes" / "src"
LETTERS = "กขคง"
COUNTS = {"ปรนัย": 4, "ถูกผิด": 3, "จับคู่": 1}
OWNER = ("© 2026 นายอธิภัทร สุตธรรม เนื้อหาเผยแพร่ภายใต้ CC BY 4.0 โค้ดภายใต้ MIT License<br>"
         "สื่อการสอนนี้จัดทำขึ้นโดยอิสระ ไม่มีความเกี่ยวข้องกับ และไม่ได้รับการรับรองจาก Python Software Foundation")


def execute(code, typed=()):
    folder = Path(tempfile.mkdtemp(dir=WORK))
    out, error = sheet.run(code, "quiz.py", list(typed), folder, {})
    return " ".join(re.sub("[\x01\x02]", "", out).split("\n")).rstrip(), error


def out(code, *typed):
    text, error = execute(code, typed)
    if error:
        raise SystemExit(f"เกิด error ที่ไม่ได้ตั้งใจ\n{code}\n{error}")
    return text


def err(code, *typed):
    """ชื่อ error ที่เกิด หรือข้อความว่างถ้าไม่เกิด"""
    error = execute(code, typed)[1]
    return error and error.splitlines()[-1].split(":")[0]


ENV = {"execute": execute, "out": out, "err": err, "random": random, "math": math, "datetime": datetime}


def parse(text):
    parts = {}
    for part in re.split(r"(?m)^## ", text)[1:]:
        kind, _, rest = part.partition("\n")
        parts[kind.strip()] = []
        for block in re.split(r"(?m)^### ", rest)[1:]:
            code = re.search(r"(?ms)^```\n(.*?)\n```$", block)
            body = block.replace(code[0], "") if code else block
            first, *lines = [x for x in body.splitlines() if x.strip()]
            pick = lambda mark: [x[len(mark):] for x in lines if x.startswith(mark)]
            q = {"text": first, "code": code and code[1], "right": pick("* "), "wrong": pick("- "), "typed": pick("< "),
                 "checks": pick("! "), "why": " ".join(pick("> ")), "truth": pick("= "), "pairs": pick("@ "), "extra": pick("+ ")}
            if len(lines) != sum(len(pick(m)) for m in ("* ", "- ", "< ", "! ", "> ", "= ", "@ ", "+ ")):
                raise SystemExit(f"อ่านบางบรรทัดไม่ได้: {first}")
            parts[kind.strip()].append(q)
    return parts


def check(kind, q):
    """คืนจำนวนการตรวจด้วยการรันจริง"""
    def need(ok, message):
        if not ok:
            raise SystemExit(f"เฉลยไม่ผ่าน: {q['text']}\n{message}")

    done = len(q["checks"])
    for line in q["checks"]:
        if kind == "จับคู่" and line in ("print", "err"):
            for pair in q["pairs"]:
                left, right = (x.strip("`") for x in pair.split(" => "))
                got = out(f"print({left})") if line == "print" else err(left)
                need(got == right, f"{left} ได้ {got}")
                need(got not in [x.strip("`") for x in q["extra"]], "ตัวหลอกถูกด้วย")
        else:
            need(eval(line, dict(ENV)), line)
    if kind == "ปรนัย":
        need(len(q["right"]) == 1 and len(q["wrong"]) == 3 and len(set(q["right"] + q["wrong"])) == 4, "ตัวเลือกไม่ครบ 4")
        if q["code"] and not q["checks"]:
            text, error = execute(q["code"], q["typed"])
            hit = lambda option: (error.splitlines()[-1].split(":")[0] in option) if error else option.strip("`") == text
            need(hit(q["right"][0]), f"ผลจริง: {text} {error}")
            need(not any(hit(x) for x in q["wrong"]), "ตัวเลือกผิดกลับถูก")
            done += 1
    elif kind == "ถูกผิด":
        need(q["truth"] in (["ถูก"], ["ผิด"]), "ไม่ได้ระบุถูกหรือผิด")
    else:
        need(len(q["pairs"]) == 3 and len(q["extra"]) == 1, "ต้องมี 3 คู่กับตัวหลอก 1 ตัว")
    need(q["why"], "ไม่มีคำอธิบาย")
    return done


def band(name, hint, new=False):
    return f'<div class="task keep{" newpage" if new else ""}"><h2>{name}</h2><span class="level">{hint}</span></div>'


def build(lesson, split=False):
    num = lesson[:2]
    title = re.search(r"(?m)^# แบบฝึกหัด บทที่ \d+: (.+)$", (ROOT / "exercises" / f"{lesson}.md").read_text(encoding="utf-8"))[1]
    parts = parse((SRC / f"{lesson}.md").read_text(encoding="utf-8"))
    if {k: len(v) for k, v in parts.items()} != COUNTS:
        raise SystemExit(f"{lesson}: จำนวนข้อไม่ครบ 10")
    try:
        checked = 0 if split else sum(bool(check(kind, q)) for kind, qs in parts.items() for q in qs)
    except (SystemExit, Exception) as e:
        raise SystemExit(f"{lesson}: {e}")

    rng, n, quiz, key = random.Random(f"quiz-{lesson}"), 0, [], []
    row = lambda n, answer, why: f'<div class="ans"><span class="num">{n}</span><b>{inline(answer)}</b><div>{inline(why)}</div></div>'
    while True:         # สลับตัวเลือก โดยไม่ให้คำตอบเป็นตัวอักษรเดียวกันเกิน 2 ข้อ
        orders = [rng.sample(q["right"] + q["wrong"], 4) for q in parts["ปรนัย"]]
        letters = "".join(LETTERS[o.index(q["right"][0])] for o, q in zip(orders, parts["ปรนัย"]))
        if max(map(letters.count, letters)) <= 2:
            break
    quiz.append(band("ปรนัย", "ข้อ 1 ถึง 4 วงกลมคำตอบที่ถูกที่สุดเพียงข้อเดียว"))
    for q, options, letter in zip(parts["ปรนัย"], orders, letters):
        n += 1
        code = f'<div class="code">{html.escape(q["code"], quote=False)}</div>' if q["code"] else ""
        longest = max(map(len, options))
        cls = "opts one" if longest > 36 else "opts four" if longest <= 13 else "opts"
        rows = "".join(f"<div><b>{a}</b><span>{inline(o)}</span></div>" for a, o in zip(LETTERS, options))
        quiz.append(f'<div class="q"><span class="num">{n}</span><p>{inline(q["text"])}</p>{code}<div class="{cls}">{rows}</div></div>')
        key.append(row(n, f"{letter}  {q['right'][0]}", q["why"]))
    quiz.append(band("ถูกหรือผิด", "ข้อ 5 ถึง 7 ขีดในช่องที่เลือก", split))
    for q in parts["ถูกผิด"]:
        n += 1
        quiz.append(f'<div class="q tf"><span class="num">{n}</span><p>{inline(q["text"])}</p>'
                    '<div class="pick"><span><i></i>ถูก</span><span><i></i>ผิด</span></div></div>')
        key.append(row(n, q["truth"][0], q["why"]))
    q = parts["จับคู่"][0]
    pairs = [p.split(" => ") for p in q["pairs"]]
    rng.shuffle(pairs)
    options = [b for _, b in pairs] + q["extra"]
    rng.shuffle(options)
    left = right = ""
    for a, b in pairs:
        n += 1
        left += f'<div class="l"><span class="num">{n}</span><i></i><span>{inline(a)}</span></div>'
        key.append(row(n, f"{LETTERS[options.index(b)]}  {b}", a))
    key.append(f'<p style="margin-top:8px">{inline(q["why"])}</p>')
    right = "".join(f'<div class="r"><b>{a}</b><span>{inline(o)}</span></div>' for a, o in zip(LETTERS, options))
    quiz.append(band("จับคู่", "ข้อ 8 ถึง 10 เขียนตัวอักษรหน้าข้อ มีตัวเลือกเกินมาหนึ่งตัว"))
    quiz.append(f'<div class="q"><p>{inline(q["text"])}</p><div class="match"><div style="display:block">{left}</div><div style="display:block">{right}</div></div></div>')

    fields = '<div class="fields quiz"><span>ชื่อ</span><span>รหัส</span><span>วันที่</span><span>คะแนน<span style="border:0">/ 10</span></span></div>'
    for name, content, head, dest in (
        ("แบบทดสอบ", quiz, fields, ROOT / "quizzes" / f"{lesson}.pdf"),
        ("เฉลยแบบทดสอบ", key, "", ROOT / "quizzes" / "answers" / f"{lesson}.pdf"),
    ):
        label = f"{name}บทที่ {num}"
        plain = f"{label} {title.replace('`', '')}"
        page = WORK / f"{'key' if content is key else 'quiz'}-{lesson}.html"
        page.write_text(
            f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>{html.escape(plain)}</title>'
            '<link rel="stylesheet" href="../../assets/worksheets/theme.css"><link rel="stylesheet" href="../../assets/worksheets/quiz.css"></head><body>'
            f'<div id="flow" data-foot="{html.escape(plain)}"><p class="course">{label}</p><div class="lesson">{inline(title)}</div>{head}'
            f'{"".join(content)}<div class="end">{OWNER}</div></div>'
            '<script src="../../assets/worksheets/paginate.js"></script></body></html>', encoding="utf-8")
        pages = sheet.to_pdf(page, dest)
        if content is quiz:
            if pages > 1 and not split:     # ไม่พอหนึ่งหน้า: ให้ถูกผิดกับจับคู่ขึ้นหน้าสองด้วยกัน
                return build(lesson, True)
            count = pages
    print(f"{lesson}: {count} หน้า เฉลยปรนัย {letters}")


if __name__ == "__main__":
    lessons = sorted(p.stem for p in SRC.glob("*.md")) if sys.argv[1] == "all" else sys.argv[1:]
    sheet.prepare()
    try:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(build, lessons))
    finally:
        sheet.cleanup()
