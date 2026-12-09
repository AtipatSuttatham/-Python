# บทที่ 14 — รวมทุกอย่าง: บัตรสะสมแต้มของทุกคน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0

    def add(self, cups):
        self.points += cups

    def info(self):
        return f"{self.owner}: {self.points} แต้ม"


orders = [("กานดา", 3), ("วิทย์", 2), ("กานดา", 8), ("สายฟ้า", 1)]
cards = {}

for name, cups in orders:
    if name not in cards:
        cards[name] = Card(name)
    cards[name].add(cups)

for name, card in cards.items():
    print(card.info())
