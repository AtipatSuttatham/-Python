# บทที่ 04 — เฉลยข้อ 2: ค่าน้ำค่าไฟ หอพักบ้านสบาย
# © 2026 นายอธิภัทร สุตธรรม — MIT License

room = input("เลขห้อง: ")
units = int(input("ใช้ไฟกี่หน่วย: "))
water = int(input("ใช้น้ำกี่หน่วย: "))
rent = 3500                # ค่าห้องต่อเดือน

electric = units * 8       # ไฟหน่วยละ 8 บาท
water_cost = water * 18    # น้ำหน่วยละ 18 บาท
total = rent + electric + water_cost

print("ห้อง " + room + " ยอดรวม " + str(total) + " บาท")
paid = input("จ่ายแล้วหรือยัง (y/n): ") == "y"
print("จ่ายแล้ว:", paid)
