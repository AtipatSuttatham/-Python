# บทที่ 09 — วนลูปในดิกชันนารี
# © 2026 นายอธิภัทร สุตธรรม — MIT License

stock = {"นม": 6, "ไข่": 9, "กาแฟ": 1}
for name, amount in stock.items():
    print(f"{name} เหลือ {amount}")
    if amount < 3:
        print(f"ต้องซื้อ {name} เพิ่ม")
