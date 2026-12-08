# บทที่ 11 — else และการถามซ้ำ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

while True:
    try:
        cups = int(input("กี่แก้ว: "))
    except ValueError:
        print("พิมพ์ตัวเลขเท่านั้น")
    else:
        break
print(f"รับ {cups} แก้ว")
