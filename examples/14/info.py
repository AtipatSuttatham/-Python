# บทที่ 14 — เมธอดที่ส่งข้อความกลับ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0

    def info(self):
        return f"{self.owner}: {self.points} แต้ม"


card = Card("ต้นน้ำ")
print(card.info())
print(card)
