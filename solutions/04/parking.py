# บทที่ 04 — เฉลยข้อ 3: ลานจอดรถตลาดเช้า
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# 1. รับข้อมูล
plate = input("ทะเบียนรถ: ")
minutes = int(input("จอดกี่นาที: "))
rate = 20                              # ชั่วโมงละ 20 บาท

# 2. คำนวณ
hours = minutes // 60                  # ชั่วโมงเต็ม
rest = minutes % 60                    # นาทีที่เหลือ
charged = (minutes + 59) // 60         # เศษของชั่วโมง ปัดขึ้นเป็นชั่วโมงเต็ม
fee = charged * rate

# 3. แสดงผล
print("รถทะเบียน", plate)
print("จอดไป", hours, "ชั่วโมง", rest, "นาที")
print("คิดเงิน", charged, "ชั่วโมง ค่าจอด", fee, "บาท")
