# บทที่ 05 — เฉลยข้อ 3: อ่านรหัสพัสดุ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# 1. รับข้อมูล และทำความสะอาด
code = input("รหัสพัสดุ: ").strip().upper()
weight = float(input("น้ำหนัก (กก.): "))

# 2. ตัดรหัสเป็นส่วน ๆ
origin = code[:2]
year = code[3:5]
month = code[5:7]
day = code[7:9]
queue = int(code[10:14])          # "0083" เป็น 83
is_express = code[-1] == "X"
fee = weight * 25

# 3. แสดงผล
print(f"ต้นทาง {origin} วันที่ {day}/{month}/20{year}")
print(f"คิวที่ {queue} ส่งด่วน: {is_express}")
print(f"ค่าส่ง {fee:,.2f} บาท")
