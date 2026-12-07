# บทที่ 09 — เฉลยข้อ 2: ห้องยืมอุปกรณ์กีฬา
# © 2026 นายอธิภัทร สุตธรรม — MIT License

stock = {"ลูกบอล": 5, "ไม้แบด": 8}
stock["เชือก"] = 3

name = input("ยืมอะไร: ").strip()
if name in stock:
    stock[name] -= 1
else:
    print(f"ไม่มี {name}")

for item, amount in stock.items():
    print(f"{item} เหลือ {amount}")
