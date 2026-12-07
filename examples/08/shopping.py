# บทที่ 08 — เก็บคำตอบของผู้ใช้ลงลิสต์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

items = []
while True:
    item = input("ต้องซื้ออะไร (Enter เพื่อจบ): ").strip()
    if item == "":
        break
    items.append(item)
for i in range(len(items)):
    print(f"{i + 1}. {items[i]}")
