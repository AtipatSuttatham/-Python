# บทที่ 06 — elif: เลือก 1 ทางจากหลายทาง
# © 2026 นายอธิภัทร สุตธรรม — MIT License

points = int(input("แต้มสะสม: "))

if points >= 500:
    level = "ทอง"
elif points >= 200:
    level = "เงิน"
elif points >= 50:
    level = "ทองแดง"
else:
    level = "ทั่วไป"

print(f"ระดับสมาชิก: {level}")
