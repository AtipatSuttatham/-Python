# บทที่ 08 — เฉลยข้อ 2: บันทึกก้าวเดิน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

steps = []

for day in range(1, 4):
    count = int(input(f"วันที่ {day} เดินกี่ก้าว: "))
    steps.append(count)

steps.sort()
print(f"มากที่สุด {steps[-1]} ก้าว")
print(f"เฉลี่ย {sum(steps) / len(steps):.0f} ก้าว")
