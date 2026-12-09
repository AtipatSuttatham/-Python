# เฉลยบทที่ 14 — ข้อ 3 กระปุกออมสิน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class PiggyBank:
    def __init__(self, owner, goal):
        self.owner = owner
        self.goal = goal
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def progress(self):
        percent = self.balance * 100 // self.goal
        return f"{self.owner} เก็บได้ {self.balance} จาก {self.goal} บาท ({percent}%)"


bank = PiggyBank("ใบเตย", 1000)
bank.deposit(200)
bank.deposit(150)
print(bank.progress())
print(bank.withdraw(500))
print(bank.withdraw(100))
print(bank.progress())
