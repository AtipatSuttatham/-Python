# บทที่ 09 — ตรวจก่อนหยิบ และใช้ get
# © 2026 นายอธิภัทร สุตธรรม — MIT License

prices = {"ลาเต้": 45, "ชาเย็น": 35, "โกโก้": 50}
name = input("เมนู: ").strip()
if name in prices:
    print(f"{name} {prices[name]} บาท")
else:
    print(f"ไม่มี {name}")
print(prices.get(name, 0))
