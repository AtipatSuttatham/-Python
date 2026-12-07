# บทที่ 09 — เซ็ตตัดค่าซ้ำ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

visits = ["กานดา", "วิทย์", "กานดา", "ใบเตย"]
people = set(visits)
print(len(visits))
print(len(people))
people.add("วิทย์")
people.add("ต้นน้ำ")
print(len(people))
