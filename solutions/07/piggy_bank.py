# บทที่ 07 — เฉลยข้อ 2: กระปุกออมสิน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

days = int(input("ออมกี่วัน: "))

total = 0
for day in range(1, days + 1):
    money = int(input(f"วันที่ {day} ออมกี่บาท: "))
    total += money

print(f"ออมได้ {total} บาท")
