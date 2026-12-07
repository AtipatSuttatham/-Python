# บทที่ 06 — if/else: ตู้กดน้ำจากบทที่ 03
# © 2026 นายอธิภัทร สุตธรรม — MIT License

price = 13
inserted = int(input("ใส่เงิน: "))

if inserted >= price:
    print(f"รับน้ำได้เลย เงินทอน {inserted - price} บาท")
else:
    print(f"เงินไม่พอ ขาดอีก {price - inserted} บาท")
