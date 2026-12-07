# บทที่ 06 — เฉลยข้อ 2: ร้านซักผ้าฟองนุ่ม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

weight = float(input("น้ำหนักผ้า (กก.): "))
hot = input("ใช้น้ำร้อนไหม (y/n): ")

if weight <= 7:
    price = 40
elif weight <= 12:
    price = 60
else:
    price = 90

if hot == "y" or hot == "Y":
    price += 10

print(f"ค่าซัก {price} บาท")
