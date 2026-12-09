# บทที่ 13 — สุ่มเลือกและสลับลำดับ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import random

menus = ["ลาเต้", "โกโก้", "ชาเย็น"]
print(random.choice(menus))

queue = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"]
random.shuffle(queue)
print(queue)
