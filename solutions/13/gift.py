# บทที่ 13 — เฉลยข้อ 3: จับฉลากของขวัญ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import random
from datetime import date


def draw(names):
    order = names.copy()
    random.shuffle(order)
    pairs = []
    for i in range(len(order)):
        receiver = order[(i + 1) % len(order)]
        pairs.append((order[i], receiver))
    return pairs


names = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"]
for giver, receiver in draw(names):
    print(f"{giver} ให้ของขวัญ {receiver}")

party = date(2026, 12, 30)
days = (party - date.today()).days
print(f"อีก {days} วันถึงงานเลี้ยง")
