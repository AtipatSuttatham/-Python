# บทที่ 12 — เฉลยข้อ 2: สมุดดื่มน้ำ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

cups = int(input("วันนี้ดื่มกี่แก้ว: "))
with open("water.txt", "a", encoding="utf-8") as file:
    file.write(f"{cups}\n")

total = 0
with open("water.txt", encoding="utf-8") as file:
    for line in file:
        total += int(line)
print(f"รวม {total} แก้ว")
