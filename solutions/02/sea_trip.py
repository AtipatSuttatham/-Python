# บทที่ 02 แบบฝึกหัดข้อ 3 — ค่าทริปเที่ยวทะเล
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# ข้อมูลทริป แก้ตรงนี้ที่เดียว
trip_name = "ทริปทะเลกับเพื่อน"
people = 4                  # int   จำนวนคน
nights = 2                  # int   จำนวนคืน
van_cost = 2400             # int   ค่ารถตู้ทั้งคัน ไป-กลับ
room_per_night = 1200       # int   ค่าห้องต่อคืน
food_per_person = 299.5     # float ค่าอาหารต่อคน
has_booked = False          # bool  จองที่พักแล้วหรือยัง

# คำนวณ
room_cost = room_per_night * nights
food_cost = food_per_person * people
total = van_cost + room_cost + food_cost

# แสดงผล
print(trip_name)
print("จำนวนคน", people, "คน")
print("ค่ารถตู้", van_cost, "บาท")
print("ค่าที่พัก", nights, "คืน", room_cost, "บาท")
print("ค่าอาหาร", food_cost, "บาท")
print("รวมทั้งทริป", total, "บาท", type(total))
print("จองที่พักแล้ว", has_booked)
