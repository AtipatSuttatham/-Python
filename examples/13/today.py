# บทที่ 13 — วันนี้วันที่เท่าไร
# © 2026 นายอธิภัทร สุตธรรม — MIT License

from datetime import date

today = date.today()
print(today)
print(today.day, today.month, today.year)
print(f"ปี พ.ศ. {today.year + 543}")
