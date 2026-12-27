# บทที่ 15 — ขั้นที่ 1: คลาส Entry เก็บหนึ่งรายการ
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


first = Entry("2026-12-27", "รับ", "ค่าขนม", 500)
second = Entry("2026-12-27", "จ่าย", "ข้าวมันไก่", 50)
print(first.info())
print(second.info())
