# เฉลยบทที่ 14 — ข้อ 2 ต้นไม้ของฉัน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Plant:
    def __init__(self, name):
        self.name = name
        self.water = 0

    def give_water(self):
        self.water += 1

    def info(self):
        return f"{self.name} รดน้ำแล้ว {self.water} ครั้ง"


cactus = Plant("กระบองเพชร")
cactus.give_water()
cactus.give_water()
print(cactus.info())
