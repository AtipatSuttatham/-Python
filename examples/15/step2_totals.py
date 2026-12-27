# บทที่ 15 — ขั้นที่ 2: รวมยอดรับและจ่าย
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


def get_totals(entries):
    totals = {"รับ": 0, "จ่าย": 0}
    for entry in entries:
        totals[entry.kind] += entry.amount
    return totals


entries = [
    Entry("2026-12-27", "รับ", "ค่าขนม", 500),
    Entry("2026-12-27", "จ่าย", "ข้าวมันไก่", 50),
    Entry("2026-12-28", "จ่าย", "สมุด", 35),
]
totals = get_totals(entries)
print(totals)
print(totals["รับ"] - totals["จ่าย"])
