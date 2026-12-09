# บทที่ 13: โมดูลมาตรฐาน `random` `math` และ `datetime`

## เป้าหมายของบทนี้

หลังจบบทนี้ คุณจะ:

- นำโมดูลมาใช้ด้วย `import` และ `from ... import ...` ได้
- สุ่มตัวเลข สุ่มเลือก และสลับลำดับด้วย `random` ได้
- ปัดเศษขึ้นลงและหารากที่สองด้วย `math` ได้
- หาวันที่วันนี้ นับวัน และบวกวันด้วย `datetime` ได้

## ต้องรู้อะไรก่อน

- บทที่ 07: `for` และ `range()`
- บทที่ 08: ลิสต์
- บทที่ 10: ฟังก์ชัน

---

## เนื้อหา

### 1. โมดูลคืออะไร

**โมดูล (module)** คือไฟล์ที่รวมฟังก์ชันไว้ให้ใช้ Python มีโมดูลมาตรฐานมาให้พร้อมกับตอนติดตั้ง ไม่ต้องติดตั้งอะไรเพิ่ม

เหมือนกล่องเครื่องมือในห้องเก็บของ มีอยู่แล้ว แต่ต้องหยิบออกมาก่อนใช้ คำสั่งที่ใช้หยิบคือ `import`

| โมดูล | ใช้ทำอะไร |
|---|---|
| `random` | สุ่ม |
| `math` | คณิตศาสตร์ |
| `datetime` | วันที่และเวลา |

### 2. `import` แล้วเรียกผ่านชื่อโมดูล

ไฟล์ [examples/13/dice.py](../examples/13/dice.py):

```python
import random

for i in range(3):
    print(random.randint(1, 6))
```

ผลลัพธ์ (สุ่ม รันแต่ละครั้งไม่เหมือนกัน):

```
6
6
1
```

- `import random` เขียนไว้ด้านบนสุดของไฟล์ ครั้งเดียวพอ
- เรียกใช้แบบ `ชื่อโมดูล.ชื่อฟังก์ชัน` เช่น `random.randint(1, 6)`
- `randint(1, 6)` สุ่มจำนวนเต็มตั้งแต่ 1 ถึง 6 **รวม 6 ด้วย** ต่างจาก `range()` ที่ไม่รวมเลขท้าย
- เลขซ้ำกันได้ เพราะแต่ละครั้งสุ่มใหม่ เหมือนทอยลูกเต๋าจริง

### 3. สุ่มเลือก และสลับลำดับ

ไฟล์ [examples/13/pick.py](../examples/13/pick.py):

```python
import random

menus = ["ลาเต้", "โกโก้", "ชาเย็น"]
print(random.choice(menus))

queue = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"]
random.shuffle(queue)
print(queue)
```

ผลลัพธ์ (สุ่ม):

```
ชาเย็น
['ใบเตย', 'กานดา', 'วิทย์', 'ต้นน้ำ']
```

| ฟังก์ชัน | ทำอะไร |
|---|---|
| `random.randint(a, b)` | สุ่มจำนวนเต็ม a ถึง b รวมทั้งสองฝั่ง |
| `random.choice(ลิสต์)` | สุ่มหยิบมาหนึ่งตัว |
| `random.shuffle(ลิสต์)` | สลับลำดับในลิสต์เดิม และส่ง `None` กลับมา |

`shuffle` แก้ลิสต์เดิมเหมือน `.sort()` ในบทที่ 08 จึงไม่ต้องเขียน `queue = random.shuffle(queue)` ถ้าเขียน จะได้ `None`

### 4. `math`: ปัดเศษและรากที่สอง

รถตู้นั่งได้คันละ 10 คน มี 23 คน ต้องใช้กี่คัน

ไฟล์ [examples/13/math_tools.py](../examples/13/math_tools.py):

```python
import math

people = 23
print(people / 10)
print(math.ceil(people / 10))
print(math.floor(people / 10))
print(math.sqrt(49))
print(math.pi)
```

ผลลัพธ์:

```
2.3
3
2
7.0
3.141592653589793
```

| ฟังก์ชัน | ทำอะไร | ตัวอย่าง |
|---|---|---|
| `math.ceil(x)` | ปัดขึ้น | 2.3 ได้ 3 |
| `math.floor(x)` | ปัดลง | 2.3 ได้ 2 |
| `math.sqrt(x)` | รากที่สอง ได้ทศนิยมเสมอ | 49 ได้ 7.0 |
| `math.pi` | ค่าพาย ไม่ต้องมีวงเล็บ เพราะเป็นค่า ไม่ใช่ฟังก์ชัน | 3.14159... |

รถตู้ต้องใช้ 3 คัน คือปัดขึ้น เพราะเหลือ 3 คนก็ต้องมีรถอีกคัน

### 5. `from ... import ...`

ถ้าใช้บางฟังก์ชันบ่อย หยิบเฉพาะชื่อนั้นมาได้ ตอนเรียกไม่ต้องเขียนชื่อโมดูลนำหน้า

ไฟล์ [examples/13/from_import.py](../examples/13/from_import.py):

```python
from math import ceil, sqrt

print(ceil(4.1))
print(sqrt(81))
```

ผลลัพธ์:

```
5
9.0
```

| เขียนแบบ | เรียกใช้แบบ |
|---|---|
| `import math` | `math.ceil(4.1)` |
| `from math import ceil` | `ceil(4.1)` |

เลือกแบบใดแบบหนึ่งก็ได้ แต่ต้องเรียกให้ตรงกับที่ import

### 6. `datetime`: วันนี้วันที่เท่าไร

ไฟล์ [examples/13/today.py](../examples/13/today.py):

```python
from datetime import date

today = date.today()
print(today)
print(today.day, today.month, today.year)
print(f"ปี พ.ศ. {today.year + 543}")
```

ผลลัพธ์ (ถ้ารันวันที่ 9 ธันวาคม 2569):

```
2026-12-09
9 12 2026
ปี พ.ศ. 2569
```

- โมดูลชื่อ `datetime` ข้างในมี `date` สำหรับวันที่ เราจึงเขียน `from datetime import date`
- `date.today()` ได้วันที่ของเครื่องตอนรัน
- `.day` `.month` `.year` ดึงวัน เดือน ปี ออกมาเป็นตัวเลข ไม่มีวงเล็บ
- ปีเป็น ค.ศ. บวก 543 จะได้ พ.ศ.

### 7. นับวัน และบวกวัน

ไฟล์ [examples/13/days_left.py](../examples/13/days_left.py):

```python
from datetime import date, timedelta

start = date(2026, 12, 9)
exam = date(2027, 1, 18)
print((exam - start).days)

due = start + timedelta(days=14)
print(due)
print(f"{due.day}/{due.month}/{due.year + 543}")
```

ผลลัพธ์:

```
40
2026-12-23
23/12/2569
```

- `date(ปี, เดือน, วัน)` สร้างวันที่ที่เรากำหนดเอง
- วันที่ลบวันที่ ได้ระยะห่าง `.days` บอกเป็นจำนวนวัน ที่นี่อีก 40 วันจะถึงวันสอบ
- `timedelta(days=14)` คือช่วงเวลา 14 วัน บวกกับวันที่ได้วันที่ใหม่ ข้ามเดือนข้ามปีให้เอง

### 8. ระวังตั้งชื่อไฟล์ซ้ำกับโมดูล

ถ้าบันทึกไฟล์ชื่อ `random.py` แล้วในไฟล์เขียน `import random` Python จะหยิบไฟล์ของเราเองแทนโมดูลมาตรฐาน

```
AttributeError: module 'random' has no attribute 'randint' (consider renaming '...random.py' since it has the same name as the standard library module named 'random' ...)
```

**วิธีแก้:** เปลี่ยนชื่อไฟล์ เช่น `dice.py` ชื่อที่ต้องเลี่ยงในบทนี้คือ `random.py` `math.py` และ `datetime.py`

### 9. รวมทุกอย่าง: สุ่มเวรรดน้ำต้นไม้

สุ่มลำดับเพื่อน 5 คน ให้รดน้ำต้นไม้คนละวัน เริ่มวันที่ 28 ธันวาคม 2569

ไฟล์ [examples/13/plant_duty.py](../examples/13/plant_duty.py):

```python
import random
from datetime import date, timedelta


def thai_date(day):
    return f"{day.day}/{day.month}/{day.year + 543}"


names = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ", "สายฟ้า"]
random.shuffle(names)
start = date(2026, 12, 28)

for i in range(len(names)):
    day = start + timedelta(days=i)
    print(thai_date(day), names[i])
```

ผลลัพธ์ (สุ่ม):

```
28/12/2569 ต้นน้ำ
29/12/2569 สายฟ้า
30/12/2569 ใบเตย
31/12/2569 วิทย์
1/1/2570 กานดา
```

- `thai_date` แปลงวันที่เป็นแบบไทย ใช้ซ้ำได้ทุกที่
- `random.shuffle` สลับรายชื่อ ทุกคนได้เวรหนึ่งวันพอดี ไม่ซ้ำ ไม่ขาด
- `timedelta(days=i)` รอบแรกบวก 0 วัน รอบถัดไปบวกเพิ่มทีละวัน และข้ามปีให้เอง

---

## ข้อผิดพลาดที่พบบ่อย

### 1. ลืม `import`

```python
print(random.randint(1, 6))
```

```
NameError: name 'random' is not defined. Did you forget to import 'random'?
```

**วิธีแก้:** เติม `import random` ไว้บนสุดของไฟล์

### 2. import แบบหนึ่ง แต่เรียกอีกแบบ

```python
from math import sqrt
print(math.sqrt(4))
```

```
NameError: name 'math' is not defined. Did you forget to import 'math'?
```

**วิธีแก้:** เรียก `sqrt(4)` หรือเปลี่ยนเป็น `import math`

### 3. ตั้งชื่อไฟล์ซ้ำกับโมดูล

**ผล:** `AttributeError` แบบในหัวข้อ 8
**วิธีแก้:** เปลี่ยนชื่อไฟล์

### 4. คิดว่า `randint` ไม่รวมเลขท้าย

```python
menus = ["ข้าวผัด", "ก๋วยเตี๋ยว", "ส้มตำ"]
print(menus[random.randint(0, 3)])
```

**ผล:** ส่วนใหญ่ทำงานปกติ แต่บางครั้งสุ่มได้ 3 แล้วเกิด `IndexError: list index out of range` บั๊กที่เกิดเป็นบางครั้งแบบนี้หายากที่สุด
**วิธีแก้:** `random.choice(menus)`

### 5. บวกเลขกับวันที่ตรง ๆ

```python
print(date(2026, 12, 9) + 7)
```

```
TypeError: unsupported operand type(s) for +: 'datetime.date' and 'int'
```

**วิธีแก้:** `date(2026, 12, 9) + timedelta(days=7)` และอย่าลืม `from datetime import date, timedelta`

### 6. วันที่ที่ไม่มีจริง

```python
print(date(2026, 2, 30))
```

```
ValueError: day is out of range for month
```

**วิธีแก้:** ตรวจวันและเดือน และเรียงลำดับเป็น ปี เดือน วัน

---

## ลองทำดู (แบบฝึกหัด)

โจทย์อยู่ในไฟล์ [exercises/13-modules.md](../exercises/13-modules.md)

- **ข้อ 1 (ง่าย):** ทายผลลัพธ์ 6 ชุด
- **ข้อ 2 (ปานกลาง):** ซ่อมโปรแกรมสุ่มเมนูกลางวันที่มีจุดผิด 4 จุด
- **ข้อ 3 (ท้าทาย):** จับฉลากของขวัญปีใหม่

ทำให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/13-modules.md)

---

## สรุป

- `import ชื่อโมดูล` แล้วเรียก `ชื่อโมดูล.ฟังก์ชัน()` หรือใช้ `from ... import ...`
- `random`: `randint` รวมเลขท้าย `choice` หยิบหนึ่งตัว `shuffle` สลับลิสต์เดิม
- `math`: `ceil` ปัดขึ้น `floor` ปัดลง `sqrt` รากที่สอง
- `datetime`: `date.today()` วันลบวันได้ `.days` บวกวันด้วย `timedelta`
- อย่าตั้งชื่อไฟล์ซ้ำกับโมดูล

บทต่อไป: **บทที่ 14 — แนะนำคลาสและออบเจกต์**

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [การใช้โมดูลและ import](https://docs.python.org/3/tutorial/modules.html#modules)
- [ฟังก์ชันสุ่มใน random](https://docs.python.org/3/library/random.html#random.randint)
- [วันที่และช่วงเวลาใน datetime](https://docs.python.org/3/library/datetime.html#available-types)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
