# บทที่ 05 — เฉลยข้อ 2: ป้ายส่งของ ร้านสบู่ใบไม้
# © 2026 นายอธิภัทร สุตธรรม — MIT License

name = input("ชื่อผู้รับ: ")
code = input("รหัสสินค้า: ")
price = 1250
name = name.strip()

size = code[-1]             # ตัวสุดท้ายคือขนาด
print(f"ผู้รับ: [{name}]")
print(f"สินค้า {code} ขนาด {size}")
print(f"เก็บเงินปลายทาง {price:,} บาท")
