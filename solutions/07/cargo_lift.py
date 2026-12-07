# บทที่ 07 — เฉลยข้อ 3: ลิฟต์ขนของ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

capacity = 300          # ลิฟต์รับได้ 300 กก.
total = 0
boxes = 0

while True:
    weight = int(input("น้ำหนักกล่อง (0 เพื่อจบ): "))
    if weight == 0:
        break
    if weight < 0:
        print("น้ำหนักไม่ถูกต้อง")
        continue
    if total + weight > capacity:
        print(f"รับไม่ได้ เหลือที่อีก {capacity - total} กก.")
        continue
    total += weight
    boxes += 1

print(f"ขึ้นลิฟต์ {boxes} กล่อง รวม {total} กก.")
