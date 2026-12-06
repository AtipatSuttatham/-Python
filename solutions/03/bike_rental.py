# บทที่ 03 แบบฝึกหัดข้อ 2 — ค่าเช่าจักรยาน (แก้แล้ว)
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# ค่าเช่าจักรยาน ร้านจักรยานริมบึง
rate = 30                  # ค่าเช่าชั่วโมงละ 30 บาท
minutes = 135              # ลูกค้าปั่นไป 135 นาที
is_member = True

hours = minutes // 60       # ชั่วโมงเต็ม
extra = minutes % 60       # นาทีที่เกิน คิดนาทีละ 1 บาท
cost = hours * rate + extra

points = 40
points += 10               # เช่าครั้งนี้ได้แต้มเพิ่ม 10

print("ปั่นไป", hours, "ชั่วโมง", extra, "นาที")
print("ค่าเช่า", cost, "บาท")
print("แต้มสะสม", points)
print("ได้คูปองไหม", points >= 50)
print("ได้ส่วนลดสมาชิกไหม", is_member and cost >= 60)
