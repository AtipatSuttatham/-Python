# บทที่ 15 — เฉลยข้อ 3: เกมทายตัวเลข
# © 2026 นายอธิภัทร สุตธรรม — MIT License

import random


def ask_guess():
    while True:
        try:
            guess = int(input("ทายเลข 1 ถึง 100: "))
        except ValueError:
            print("พิมพ์จำนวนเต็มเท่านั้น")
        else:
            if guess >= 1 and guess <= 100:
                return guess
            print("ต้องอยู่ระหว่าง 1 ถึง 100")


def load_best():
    try:
        with open("best.txt", encoding="utf-8") as file:
            return int(file.read())
    except FileNotFoundError:
        return 0


def save_best(count):
    with open("best.txt", "w", encoding="utf-8") as file:
        file.write(f"{count}")


def play():
    secret = random.randint(1, 100)
    count = 0
    while True:
        guess = ask_guess()
        count += 1
        if guess < secret:
            print("น้อยไป")
        elif guess > secret:
            print("มากไป")
        else:
            return count


count = play()
print(f"ถูกต้อง ทาย {count} ครั้ง")
best = load_best()
if best == 0 or count < best:
    save_best(count)
    print("สถิติใหม่")
else:
    print(f"สถิติเดิมคือ {best} ครั้ง")
