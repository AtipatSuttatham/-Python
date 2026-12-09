# บทที่ 13 — รวมทุกอย่าง: สุ่มเวรรดน้ำต้นไม้
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import random
from datetime import date, timedelta


def thai_date(day):
    return f"{day.day}/{day.month}/{day.year + 543}"


names = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ", "สายฟ้า"]
random.shuffle(names)
start = date(2026, 12, 28)

for i in range(len(names)):
    day = start + timedelta(days=i)
    print(thai_date(day), names[i])
