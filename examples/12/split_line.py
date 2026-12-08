# บทที่ 12 — แยกข้อมูลในบรรทัดด้วย split
# © 2026 นายอธิภัทร สุตธรรม — MIT License

line = "ลาเต้,55\n"
name, price = line.strip().split(",")
print(name)
print(price * 2)
print(int(price) * 2)
