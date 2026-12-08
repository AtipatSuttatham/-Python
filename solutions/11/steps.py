# บทที่ 11 — เฉลยข้อ 3: สมุดนับก้าว
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def average(numbers):
    return sum(numbers) / len(numbers)


steps = []
while True:
    text = input("จำนวนก้าว: ")
    if text == "จบ":
        break
    try:
        steps.append(int(text))
    except ValueError:
        print("ข้าม ไม่ใช่ตัวเลข")

try:
    print(f"เฉลี่ย {average(steps)} ก้าว")
except ZeroDivisionError:
    print("ยังไม่มีข้อมูล")
