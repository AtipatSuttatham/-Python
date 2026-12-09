# บทที่ 14 — คลาสแรก: บัตรสะสมแต้ม
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0


a = Card("กานดา")
b = Card("วิทย์")
a.points = 3
print(a.owner, a.points)
print(b.owner, b.points)
