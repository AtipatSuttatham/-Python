# บทที่ 11 — เฉลยข้อ 2: ตู้ขนม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

prices = {"คุกกี้": 25, "เยลลี่": 15}

try:
    name = input("ขนม: ")
    count = int(input("กี่ชิ้น: "))
    total = prices[name] * count
except ValueError:
    print("จำนวนต้องเป็นตัวเลข")
except KeyError:
    print("ไม่มีขนมนี้")
else:
    print(f"รวม {total} บาท")
