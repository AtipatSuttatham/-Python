# บทที่ 09 — รวมทุกอย่าง: ตะกร้าที่นับจำนวนแก้ว
# © 2026 นายอธิภัทร สุตธรรม — MIT License

prices = {"ลาเต้": 45, "ชาเย็น": 35, "โกโก้": 50}
cart = {}
while True:
    name = input("เมนู (Enter เพื่อจบ): ").strip()
    if name == "":
        break
    if name not in prices:
        print("ไม่มีเมนูนี้")
        continue
    cart[name] = cart.get(name, 0) + 1

total = 0
for name, cups in cart.items():
    cost = prices[name] * cups
    print(f"{name} {cups} แก้ว {cost} บาท")
    total += cost
print(f"รวม {total} บาท")
