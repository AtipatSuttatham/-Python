# บทที่ 12 — รวมทุกอย่าง: สมุดรายจ่าย
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def read_items():
    try:
        with open("expense.txt", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        return []


def add_item(name, price):
    with open("expense.txt", "a", encoding="utf-8") as file:
        file.write(f"{name},{price}\n")


total = 0
for line in read_items():
    name, price = line.strip().split(",")
    print(f"{name} {price} บาท")
    total += int(price)
print(f"รวม {total} บาท")


new_name = input("จ่ายค่าอะไร: ")
new_price = int(input("กี่บาท: "))
add_item(new_name, new_price)
print("บันทึกแล้ว")
