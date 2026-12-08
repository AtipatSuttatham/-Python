# บทที่ 10 — เฉลยข้อ 3: หารค่าทริป
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def ask_number(text, low=1):
    while True:
        number = int(input(text))
        if number >= low:
            return number
        print(f"ต้องตั้งแต่ {low} ขึ้นไป")


def share(total, people):
    return total // people, total % people


total = ask_number("ค่าใช้จ่ายรวม: ")
people = ask_number("กี่คน: ", low=2)
each, left = share(total, people)
print(f"จ่ายคนละ {each} บาท")
if left > 0:
    print(f"ยังขาดอีก {left} บาท")
