# บทที่ 14: แนะนำคลาสและออบเจกต์

## เป้าหมายของบทนี้

หลังจบบทนี้ คุณจะ:

- อธิบายได้ว่าคลาสกับออบเจกต์ต่างกันอย่างไร
- สร้างคลาสด้วย `class` และ `__init__` ได้
- เก็บข้อมูลในออบเจกต์ด้วย `self.ชื่อ` ได้
- เขียนเมธอดและเรียกใช้ด้วยจุดได้

บทนี้เป็นแค่ **จุดเริ่มต้น** ของการเขียนโปรแกรมเชิงวัตถุ (OOP) เนื้อหาที่ลึกกว่านี้ เช่น การสืบทอดคลาส ยังไม่ต้องรู้ในคอร์สนี้

## ต้องรู้อะไรก่อน

- บทที่ 05: เมธอดของสตริง เช่น `.upper()`
- บทที่ 09: ดิกชันนารี และ `.items()`
- บทที่ 10: ฟังก์ชัน `def` และ `return`

---

## เนื้อหา

### 1. เราใช้ออบเจกต์มาตลอด

ไฟล์ [examples/14/already.py](../examples/14/already.py):

```python
from datetime import date

name = "latte"
day = date(2026, 12, 9)

print(type(name))
print(type(day))
print(name.upper())
print(day.year)
```

ผลลัพธ์:

```
<class 'str'>
<class 'datetime.date'>
LATTE
2026
```

- `type()` ตอบว่าข้อมูลเป็น **คลาส (class)** อะไร ข้อความเป็นคลาส `str` วันที่เป็นคลาส `date`
- ข้อมูลแต่ละชิ้นเรียกว่า **ออบเจกต์ (object)** ออบเจกต์มีทั้งข้อมูลข้างใน (`day.year`) และคำสั่งของตัวเอง (`name.upper()`)
- คำสั่งที่ติดมากับออบเจกต์ เราเรียกว่า **เมธอด** ตั้งแต่บทที่ 05 แล้ว

บทนี้เราจะสร้างคลาสของเราเอง

### 2. คลาสคือแม่พิมพ์ ออบเจกต์คือชิ้นที่ได้

ร้านกาแฟบ้านสวนมีบัตรสะสมแต้ม ทุกใบหน้าตาเหมือนกัน คือมีชื่อเจ้าของและจำนวนแต้ม แต่ค่าในแต่ละใบไม่เหมือนกัน

- **คลาส** เหมือนแม่พิมพ์บัตร บอกว่าบัตรต้องมีอะไรบ้าง
- **ออบเจกต์** คือบัตรแต่ละใบที่พิมพ์ออกมา

ไฟล์ [examples/14/first_class.py](../examples/14/first_class.py):

```python
class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0


a = Card("กานดา")
b = Card("วิทย์")
a.points = 3
print(a.owner, a.points)
print(b.owner, b.points)
```

ผลลัพธ์:

```
กานดา 3
วิทย์ 0
```

| ส่วนของโค้ด | ความหมาย |
|---|---|
| `class Card:` | สร้างคลาสชื่อ `Card` นิยมขึ้นต้นด้วยตัวใหญ่ |
| `def __init__(self, owner):` | ฟังก์ชันพิเศษ ทำงานเองตอนสร้างบัตรใบใหม่ |
| `self` | บัตรใบที่กำลังสร้างอยู่ |
| `self.owner = owner` | เก็บชื่อไว้ในบัตรใบนั้น |
| `Card("กานดา")` | พิมพ์บัตรใบใหม่ ส่ง `"กานดา"` ไปเป็น `owner` |

- `__init__` มีขีดล่าง **สองตัว** ทั้งหน้าและหลัง
- ข้อมูลที่ติดกับออบเจกต์ เช่น `a.owner` และ `a.points` เรียกว่า **แอตทริบิวต์ (attribute)**
- เปลี่ยน `a.points` แล้ว `b.points` ยังเป็น 0 เพราะเป็นบัตรคนละใบ

### 3. เมธอด: ฟังก์ชันที่อยู่ในคลาส

ไฟล์ [examples/14/methods.py](../examples/14/methods.py):

```python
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
```

ผลลัพธ์:

```
11
True
1
False
```

- ซื้อหนึ่งแก้วได้หนึ่งแต้ม ครบ 10 แต้มแลกฟรีหนึ่งแก้ว
- เมธอดเขียนด้วย `def` เหมือนฟังก์ชัน แต่ย่อหน้าอยู่ในคลาส และ **พารามิเตอร์ตัวแรกต้องเป็น `self`**
- `redeem` ส่ง `True` กลับเมื่อแลกสำเร็จ และ `False` เมื่อแต้มไม่พอ

### 4. `self` มาจากไหน

ตอนเรียก เราไม่ได้ส่ง `self` เอง Python ส่งออบเจกต์หน้าจุดไปให้

| ตอนเรียก | Python ส่งค่าให้ |
|---|---|
| `card.add(4)` | `self` คือ `card` และ `cups` คือ `4` |
| `card.redeem()` | `self` คือ `card` |

เพราะแบบนี้ เมธอดเดียวกันจึงใช้กับบัตรกี่ใบก็ได้ `self` จะเป็นบัตรใบที่อยู่หน้าจุดเสมอ

### 5. เมธอดที่ส่งข้อความกลับ

ไฟล์ [examples/14/info.py](../examples/14/info.py):

```python
class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0

    def info(self):
        return f"{self.owner}: {self.points} แต้ม"


card = Card("ต้นน้ำ")
print(card.info())
print(card)
```

ผลลัพธ์ (เลขท้ายบรรทัดสองเปลี่ยนทุกครั้งที่รัน):

```
ต้นน้ำ: 0 แต้ม
<__main__.Card object at 0x000002CDC0C470E0>
```

- `print(card)` ตรง ๆ ได้แค่ชื่อคลาสกับตำแหน่งในหน่วยความจำ อ่านไม่รู้เรื่อง
- จึงเขียนเมธอด `info()` จัดข้อความเอง แล้วค่อย `print`

### 6. รวมทุกอย่าง: บัตรสะสมแต้มของทุกคน

มีรายการสั่งกาแฟทั้งวัน ให้รวมแต้มของแต่ละคน คนที่มาครั้งแรกให้ทำบัตรใหม่

ไฟล์ [examples/14/coffee_points.py](../examples/14/coffee_points.py):

```python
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
```

ผลลัพธ์:

```
กานดา: 11 แต้ม
วิทย์: 2 แต้ม
สายฟ้า: 1 แต้ม
```

- ดิกชันนารี `cards` ใช้ชื่อเป็น key และเก็บ **ออบเจกต์** เป็น value
- `if name not in cards:` ทำบัตรใหม่เฉพาะคนที่ยังไม่มี กานดามาสองครั้งจึงมีบัตรใบเดียว
- `cards[name].add(cups)` หยิบบัตรออกจากดิกชันนารี แล้วเรียกเมธอดต่อได้เลย

### 7. เมื่อไรควรใช้คลาส

- เมื่อมีข้อมูลหลายอย่างที่ไปด้วยกันเสมอ เช่น ชื่อกับแต้ม และมีคำสั่งที่ทำกับข้อมูลชุดนั้น
- เมื่อต้องมีของแบบเดียวกันหลายชิ้น เช่น บัตรหลายใบ
- งานสั้น ๆ ใช้ตัวแปร ลิสต์ ดิกชันนารี และฟังก์ชันก็พอ ไม่จำเป็นต้องมีคลาสทุกโปรแกรม

---

## ข้อผิดพลาดที่พบบ่อย

### 1. ลืม `self` ในวงเล็บของเมธอด

```python
    def add(cups):
        self.points += cups
```

```
TypeError: Card.add() takes 1 positional argument but 2 were given
```

เราส่งค่าเดียว แต่ Python ส่ง `card` ไปให้อีกตัวเป็น `self` จึงนับได้สองตัว
**วิธีแก้:** `def add(self, cups):`

### 2. ลืม `self.` หน้าชื่อตัวแปร

```python
    def __init__(self, owner):
        self.owner = owner
        points = 0
```

```
AttributeError: 'Card' object has no attribute 'points'
```

`points = 0` เป็นแค่ตัวแปรในฟังก์ชัน หายไปเมื่อฟังก์ชันจบ ไม่ได้เก็บในบัตร
**วิธีแก้:** `self.points = 0`

### 3. ขีดล่างไม่ครบสองตัว

```python
    def _init_(self, owner):
```

```
TypeError: Card() takes no arguments
```

**วิธีแก้:** `__init__` ขีดล่างสองตัวทั้งหน้าและหลัง

### 4. สร้างออบเจกต์แต่ลืมส่งค่า

```python
card = Card()
```

```
TypeError: Card.__init__() missing 1 required positional argument: 'owner'
```

**วิธีแก้:** `Card("กานดา")` ส่งค่าให้ครบตามพารามิเตอร์ของ `__init__` ไม่ต้องนับ `self`

### 5. ลืมวงเล็บตอนเรียกเมธอด

```python
print(card.info)
```

```
<bound method Card.info of <__main__.Card object at 0x...>>
```

ไม่มี error แต่ได้ตัวเมธอด ไม่ได้ผลจากการเรียก
**วิธีแก้:** `print(card.info())`

### 6. พิมพ์ชื่อเมธอดผิด

```python
card.Add(1)
```

```
AttributeError: 'Card' object has no attribute 'Add'. Did you mean: 'add'?
```

**วิธีแก้:** ชื่อตัวเล็กตัวใหญ่ต้องตรงกับที่ `def` ไว้

---

## ลองทำดู (แบบฝึกหัด)

โจทย์อยู่ในไฟล์ [exercises/14-classes.md](../exercises/14-classes.md)

- **ข้อ 1 (ง่าย):** ทายผลลัพธ์ 6 ชุด
- **ข้อ 2 (ปานกลาง):** ซ่อมคลาสต้นไม้ที่มีจุดผิด 4 จุด
- **ข้อ 3 (ท้าทาย):** เขียนคลาสกระปุกออมสิน

ทำให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/14-classes.md)

---

## สรุป

- **คลาส** คือแม่พิมพ์ **ออบเจกต์** คือชิ้นที่สร้างจากแม่พิมพ์ ข้อความและวันที่ที่เคยใช้ก็เป็นออบเจกต์
- `__init__` ทำงานตอนสร้างออบเจกต์ ใช้เก็บค่าเริ่มต้นด้วย `self.ชื่อ = ค่า`
- เมธอดคือฟังก์ชันในคลาส พารามิเตอร์ตัวแรกเป็น `self` เสมอ
- เรียกใช้แบบ `ออบเจกต์.เมธอด()` Python ส่งออบเจกต์หน้าจุดไปเป็น `self` เอง
- ออบเจกต์แต่ละชิ้นเก็บค่าของตัวเอง แก้ชิ้นหนึ่งไม่กระทบอีกชิ้น

บทต่อไป: **บทที่ 15 — โปรเจกต์ท้ายคอร์ส**

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [คลาสและออบเจกต์เบื้องต้น](https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes)
- [เมธอดและ self](https://docs.python.org/3/tutorial/classes.html#method-objects)
- [ความหมายของคำว่า object](https://docs.python.org/3/glossary.html#term-object)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
