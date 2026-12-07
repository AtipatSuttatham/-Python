# บทที่ 07 — for กับข้อความ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

code = "BS-0417"
digits = 0
for letter in code:
    if letter in "0123456789":
        digits += 1
print(f"มีตัวเลข {digits} ตัว")
