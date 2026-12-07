# บทที่ 08 — เฉลยข้อ 3: คิวร้านตัดผม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

queue = []

while True:
    command = input("คำสั่ง (a เพิ่ม, n เรียก, q ปิดร้าน): ").strip().lower()
    if command == "q":
        break
    elif command == "a":
        name = input("ชื่อลูกค้า: ").strip()
        if name in queue:
            print("ชื่อนี้อยู่ในคิวแล้ว")
        else:
            queue.append(name)
            print(f"{name} ได้คิวที่ {len(queue)}")
    elif command == "n":
        if len(queue) == 0:
            print("ไม่มีคิว")
        else:
            name = queue.pop(0)
            print(f"เชิญคุณ{name}")
    else:
        print("ไม่รู้จักคำสั่งนี้")

print(f"ปิดร้าน เหลือ {len(queue)} คิว")
