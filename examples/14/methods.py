# บทที่ 14 — เมธอด: สะสมแต้มและแลกแต้ม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0

    def add(self, cups):
        self.points += cups

    def redeem(self):
        if self.points >= 10:
            self.points -= 10
            return True
        return False


card = Card("ใบเตย")
card.add(4)
card.add(7)
print(card.points)
print(card.redeem())
print(card.points)
print(card.redeem())
