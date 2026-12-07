# บทที่ 06 — เฉลยข้อ 3: ค่าปรับห้องสมุดริมคลอง
# © 2026 นายอธิภัทร สุตธรรม — MIT License

days = int(input("คืนช้ากี่วัน: "))

if days < 0:
    print("จำนวนวันไม่ถูกต้อง")
elif days == 0:
    print("ขอบคุณที่คืนตรงเวลา")
else:
    if days <= 7:
        fine = days * 2
    else:
        fine = 14 + (days - 7) * 5
    if fine > 100:
        fine = 100
    print(f"ค่าปรับ {fine} บาท")
