# บทที่ 06 — รวมทุกอย่าง: สั่งเครื่องดื่ม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

menu = input("เมนู (latte/tea): ").strip().lower()
is_member = input("เป็นสมาชิกไหม (y/n): ").strip().lower() == "y"

if menu == "latte":
    price = 45
elif menu == "tea":
    price = 35
else:
    price = 0

if price == 0:
    print("ไม่มีเมนูนี้")
elif is_member:
    print(f"ราคาสมาชิก {price - 5} บาท")
else:
    print(f"ราคา {price} บาท")
