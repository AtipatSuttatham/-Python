# เฉลย บทที่ 15: โปรเจกต์ท้ายคอร์ส

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย โปรเจกต์มีวิธีทำได้หลายแบบ ถ้าของคุณได้ผลถูกและผ่านการทดสอบ ก็ถือว่าถูก แม้โค้ดไม่เหมือนเฉลย

---

## ข้อ 1 (ง่าย): รายจ่ายที่แพงที่สุด

โปรแกรมเต็มที่รวมข้อ 1 และ 2 อยู่ที่ [solutions/15/money_book_plus.py](15/money_book_plus.py)

```python
def show_top(entries):
    expenses = []
    for entry in entries:
        if entry.kind == "จ่าย":
            expenses.append(entry)
    if len(expenses) == 0:
        print("ยังไม่มีรายจ่าย")
    else:
        top = expenses[0]
        for entry in expenses:
            if entry.amount > top.amount:
                top = entry
        print("แพงที่สุด:", top.info())
```

- รอบแรกคัดเฉพาะรายจ่าย ไม่อย่างนั้นค่าขนม 500 บาทซึ่งเป็นรายรับจะชนะ
- ตรวจลิสต์ว่างก่อน เพราะ `expenses[0]` ของลิสต์ว่างเกิด `IndexError`
- `top` เก็บทั้งออบเจกต์ ไม่ใช่แค่จำนวนเงิน จึงเรียก `top.info()` ได้

---

## ข้อ 2 (ปานกลาง): ลบรายการล่าสุด

```python
def undo_last(entries):
    if len(entries) == 0:
        print("ไม่มีรายการให้ลบ")
    else:
        last = entries.pop()
        with open("money.txt", "w", encoding="utf-8") as file:
            file.write("")
        for entry in entries:
            save_entry(entry)
        print("ลบแล้ว:", last.info())
```

- `entries.pop()` เอาตัวท้ายออกจากลิสต์ และส่งตัวนั้นกลับมาให้แสดง
- เปิดด้วย `"w"` แล้วเขียนข้อความว่าง เพื่อล้างไฟล์ จากนั้นเรียก `save_entry` ที่มีอยู่แล้วกับทุกรายการที่เหลือ ถ้าไม่ล้างก่อน รายการจะซ้ำ

เพิ่มสองเมนูในลูป:

```python
    elif choice == "4":
        show_top(entries)
    elif choice == "5":
        undo_last(entries)
```

**สังเกต:** ถ้าลืมเขียนไฟล์ใหม่ ดูสมุดจะเห็นว่าลบแล้ว แต่ปิดเปิดใหม่รายการจะกลับมา จึงต้องทดสอบด้วยการปิดเปิดเสมอ

---

## ข้อ 3 (ท้าทาย): เกมทายตัวเลข

ไฟล์ [solutions/15/guess_game.py](15/guess_game.py):

```python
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
```

- `ask_guess` ส่งกลับเฉพาะเลขที่ใช้ได้ การพิมพ์ผิดจึงไม่ถูกนับ เพราะ `count += 1` อยู่ใน `play`
- `load_best` ส่ง 0 เมื่อยังไม่มีสถิติ ใช้ 0 ได้ เพราะไม่มีใครทายถูกใน 0 ครั้ง
- ต้องตรวจ `best == 0` ด้วย ไม่อย่างนั้นครั้งแรกจะไม่มีวันได้สถิติใหม่ เพราะไม่มีเลขไหนน้อยกว่า 0
- ถ้าอยากทายให้ได้น้อยครั้ง ให้ทายตรงกลางของช่วงที่เหลือทุกครั้ง ไม่เกิน 7 ครั้งก็ถูกเสมอ

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
