# บทที่ 15 — เฉลยข้อ 1 และ 2: สมุดรายรับรายจ่าย เพิ่มสองเมนู
# © 2026 นายอธิภัทร สุตธรรม — MIT License

from datetime import date


class Entry:
    def __init__(self, day, kind, name, amount):
        self.day = day
        self.kind = kind
        self.name = name
        self.amount = amount

    def info(self):
        text = f"{self.day} {self.kind} {self.name}"
        return f"{text} {self.amount:.2f} บาท"


def get_totals(entries):
    totals = {"รับ": 0, "จ่าย": 0}
    for entry in entries:
        totals[entry.kind] += entry.amount
    return totals


def save_entry(entry):
    line = f"{entry.day},{entry.kind},{entry.name},{entry.amount}"
    with open("money.txt", "a", encoding="utf-8") as file:
        file.write(f"{line}\n")


def load_entries():
    entries = []
    try:
        with open("money.txt", encoding="utf-8") as file:
            for line in file:
                day, kind, name, amount = line.strip().split(",")
                entries.append(Entry(day, kind, name, float(amount)))
    except FileNotFoundError:
        print("เริ่มสมุดเล่มใหม่")
    return entries


def ask_amount():
    while True:
        try:
            amount = float(input("กี่บาท: "))
        except ValueError:
            print("พิมพ์ตัวเลขเท่านั้น")
        else:
            if amount > 0:
                return amount
            print("ต้องมากกว่า 0")


def add_entry(entries, kind):
    name = input("รายการ: ").strip().replace(",", "")
    amount = ask_amount()
    entry = Entry(date.today(), kind, name, amount)
    entries.append(entry)
    save_entry(entry)
    print("บันทึกแล้ว")


def show_book(entries):
    for entry in entries:
        print(entry.info())
    totals = get_totals(entries)
    income = totals["รับ"]
    expense = totals["จ่าย"]
    print(f"รับ {income:.2f} จ่าย {expense:.2f} บาท")
    print(f"คงเหลือ {income - expense:.2f} บาท")


def show_top(entries):
    expenses = []
    for entry in entries:
        if entry.kind == "จ่าย":
            expenses.append(entry)
    if len(expenses) == 0:
        print("ยังไม่มีรายจ่าย")
    else:
        top = expenses[0]
        for entry in expenses:
            if entry.amount > top.amount:
                top = entry
        print("แพงที่สุด:", top.info())


def undo_last(entries):
    if len(entries) == 0:
        print("ไม่มีรายการให้ลบ")
    else:
        last = entries.pop()
        with open("money.txt", "w", encoding="utf-8") as file:
            file.write("")
        for entry in entries:
            save_entry(entry)
        print("ลบแล้ว:", last.info())


entries = load_entries()
while True:
    print("1 รายรับ  2 รายจ่าย  3 ดูสมุด")
    print("4 จ่ายแพงที่สุด  5 ลบรายการล่าสุด  0 ออก")
    choice = input("เลือก: ").strip()
    if choice == "1":
        add_entry(entries, "รับ")
    elif choice == "2":
        add_entry(entries, "จ่าย")
    elif choice == "3":
        show_book(entries)
    elif choice == "4":
        show_top(entries)
    elif choice == "5":
        undo_last(entries)
    elif choice == "0":
        print("แล้วพบกันใหม่")
        break
    else:
        print("ไม่มีเมนูนี้")
