# บทที่ 13 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import math
import random
from datetime import date, timedelta

print("ชุด 1")
print(math.ceil(10 / 4), math.floor(10 / 4))

print("ชุด 2")
print(math.sqrt(9))

print("ชุด 3")
print(random.randint(5, 5))

print("ชุด 4")
cards = ["A", "B", "C"]
random.shuffle(cards)
print(len(cards), "B" in cards)

print("ชุด 5")
print(date(2026, 12, 31) + timedelta(days=1))

print("ชุด 6")
print((date(2027, 1, 1) - date(2026, 12, 25)).days)
