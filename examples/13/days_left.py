# บทที่ 13 — นับวันและบวกวัน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

from datetime import date, timedelta

start = date(2026, 12, 9)
exam = date(2027, 1, 18)
print((exam - start).days)

due = start + timedelta(days=14)
print(due)
print(f"{due.day}/{due.month}/{due.year + 543}")
