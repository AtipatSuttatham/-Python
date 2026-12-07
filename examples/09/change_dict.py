# บทที่ 09 — เพิ่ม แก้ และลบ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

stock = {"นม": 4, "ไข่": 12}
stock["กาแฟ"] = 2
stock["นม"] = 6
stock["ไข่"] -= 3
print(stock)
stock.pop("กาแฟ")
print(stock)
