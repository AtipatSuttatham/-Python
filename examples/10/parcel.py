# บทที่ 10 — รวมทุกอย่าง: ตู้ส่งพัสดุ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def ask_number(text):
    while True:
        number = int(input(text))
        if number > 0:
            return number
        print("ต้องมากกว่า 0")


def shipping(weight, express=False):
    cost = 30
    if weight > 2:
        cost += (weight - 2) * 10
    if express:
        cost += 40
    return cost


kilos = ask_number("น้ำหนัก (กก.): ")
normal = shipping(kilos)
fast = shipping(kilos, express=True)
print(f"ส่งธรรมดา {normal} บาท")
print(f"ส่งด่วน {fast} บาท")
