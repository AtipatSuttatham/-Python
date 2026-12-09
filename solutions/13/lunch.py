# บทที่ 13 — เฉลยข้อ 2: สุ่มเมนูกลางวัน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import math
import random
from datetime import date, timedelta

menus = ["ข้าวผัด", "ก๋วยเตี๋ยว", "ส้มตำ"]
today = date.today()
tomorrow = today + timedelta(days=1)
pick = random.choice(menus)
budget = math.ceil(250 / 3)
print(f"พรุ่งนี้ วันที่ {tomorrow.day} กิน {pick}")
print(f"งบไม่เกิน {budget} บาท")
