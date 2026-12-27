# บทที่ 15 — ขั้นที่ 3: บันทึกและอ่านไฟล์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Entry:
    def __init__(self, day, kind, name, amount):
        self.day = day
        self.kind = kind
        self.name = name
        self.amount = amount

    def info(self):
        text = f"{self.day} {self.kind} {self.name}"
        return f"{text} {self.amount:.2f} บาท"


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


save_entry(Entry("2026-12-27", "รับ", "ค่าขนม", 500))
for entry in load_entries():
    print(entry.info())
