# บทที่ 08 — รวมทุกอย่าง: สั่งเครื่องดื่มหลายแก้ว
# © 2026 นายอธิภัทร สุตธรรม — MIT License

menu = [("ลาเต้", 45), ("ชาเย็น", 35), ("โกโก้", 50)]
for i in range(len(menu)):
    name, price = menu[i]
    print(f"{i + 1}. {name} {price} บาท")

cart = []
total = 0
while True:
    number = int(input("เลือกเบอร์ (0 เพื่อจบ): "))
    if number == 0:
        break
    if number < 0 or number > len(menu):
        print("ไม่มีเบอร์นี้")
        continue
    name, price = menu[number - 1]
    cart.append(name)
    total += price

print(f"สั่ง {len(cart)} แก้ว รวม {total} บาท")
