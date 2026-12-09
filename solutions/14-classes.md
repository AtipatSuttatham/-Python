# เฉลย บทที่ 14: แนะนำคลาสและออบเจกต์

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย การติดแล้วหาทางออกเองคือวิธีเรียนเขียนโปรแกรมที่ได้ผลที่สุด

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

ไฟล์ [solutions/14/predict.py](14/predict.py)

| ชุด | ผล | เหตุผล |
|---|---|---|
| 1 | `5 3` | สร้างกล่องสองใบ ขนาดตามที่ส่งไป |
| 2 | `3` | ใส่ 2 ชิ้น กล่องจุ 5 เหลือที่ว่าง 3 |
| 3 | `3 0` | `a` มี 2 บวก 1 เป็น 3 ส่วน `b` ยังไม่ถูกใส่อะไร |
| 4 | `-1` | ใส่ 4 ชิ้นในกล่องที่จุ 3 คลาสนี้ไม่ได้ตรวจ จึงติดลบ |
| 5 | `4` | `c = a` ไม่ได้สร้างกล่องใหม่ `c` กับ `a` คือกล่องใบเดียวกัน |
| 6 | `<class '__main__.Box'>` | `a` เป็นออบเจกต์ของคลาส `Box` ที่เราเขียนเองในไฟล์หลัก |

**สังเกต:** ชุด 4 บอกว่าคลาสทำตามที่เราเขียนเท่านั้น ถ้าอยากห้ามใส่เกิน ต้องเขียน `if` ตรวจเองในเมธอด `put`

---

## ข้อ 2 (ปานกลาง): ซ่อมคลาสต้นไม้

ไฟล์ [solutions/14/plant.py](14/plant.py):

```python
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
```

**จุดผิดตามลำดับที่เจอ** (เลขบรรทัดนับตามโค้ดในโจทย์):

| รอบ | สิ่งที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|---|
| 1 | บรรทัด 14 `TypeError: Plant() takes no arguments` | `_init_` ขีดล่างไม่ครบ Python จึงไม่รู้ว่าเป็นฟังก์ชันตอนสร้าง | `__init__` |
| 2 | บรรทัด 8 `AttributeError: 'Plant' object has no attribute 'water'` | `water = 0` ไม่ได้เก็บในออบเจกต์ | `self.water = 0` |
| 3 | แสดง `<bound method Plant.info of ...>` ไม่มี error | ลืมวงเล็บตอนเรียก | `cactus.info()` |
| 4 | บรรทัด 17 `TypeError: Plant.info() takes 0 positional arguments but 1 was given` | ลืม `self` ในวงเล็บของเมธอด | `def info(self):` |

**สังเกต:**

- รอบที่ 2 error เกิดตอนเรียก `give_water` บรรทัด 15 แต่ข้อความชี้ไปบรรทัด 8 ในเมธอด เพราะบรรทัดนั้นคือที่ที่พังจริง
- รอบที่ 3 กับ 4 เกี่ยวกัน แก้วงเล็บแล้วจึงเห็นว่าเมธอดลืม `self`

---

## ข้อ 3 (ท้าทาย): กระปุกออมสิน

ไฟล์ [solutions/14/piggy_bank.py](14/piggy_bank.py):

```python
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
```

**อธิบาย:**

- `__init__` รับเจ้าของกับเป้าหมาย ส่วนยอดเงินเริ่มที่ 0 เสมอ จึงไม่ต้องรับเป็นพารามิเตอร์
- `withdraw` ตรวจก่อนว่าเงินพอไหม ถ้าไม่พอ `return False` ทันที บรรทัดหักเงินจึงไม่ทำงาน
- `progress` คูณ 100 ก่อนหาร ถ้าหารก่อน `350 // 1000` จะได้ 0 ทุกครั้ง

**ลองต่อยอด:** ให้ `progress()` ต่อท้ายว่า "ครบเป้าแล้ว" เมื่อยอดเงินถึงเป้าหมาย

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
