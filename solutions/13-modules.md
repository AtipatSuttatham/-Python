# เฉลย บทที่ 13: โมดูลมาตรฐาน

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย การติดแล้วหาทางออกเองคือวิธีเรียนเขียนโปรแกรมที่ได้ผลที่สุด

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

ไฟล์ [solutions/13/predict.py](13/predict.py)

| ชุด | ผล | เหตุผล |
|---|---|---|
| 1 | `3 2` | 10 / 4 คือ 2.5 ปัดขึ้นได้ 3 ปัดลงได้ 2 |
| 2 | `3.0` | `sqrt` ให้ทศนิยมเสมอ |
| 3 | `5` | ช่วง 5 ถึง 5 มีเลขเดียว และ `randint` รวมเลขท้าย |
| 4 | `3 True` | สลับแค่ลำดับ ของยังครบสามตัว |
| 5 | `2027-01-01` | บวกหนึ่งวันจากวันสิ้นปี ข้ามปีให้เอง |
| 6 | `7` | 25 ธันวาคม ถึง 1 มกราคม ห่างกัน 7 วัน |

---

## ข้อ 2 (ปานกลาง): ซ่อมโปรแกรมสุ่มเมนูกลางวัน

ไฟล์ [solutions/13/lunch.py](13/lunch.py):

```python
import math
import random
from datetime import date, timedelta

menus = ["ข้าวผัด", "ก๋วยเตี๋ยว", "ส้มตำ"]
today = date.today()
tomorrow = today + timedelta(days=1)
pick = random.choice(menus)
budget = math.ceil(250 / 3)
print(f"พรุ่งนี้ วันที่ {tomorrow.day} กิน {pick}")
print(f"งบไม่เกิน {budget} บาท")
```

**จุดผิดตามลำดับที่เจอ** (เลขบรรทัดนับตามโค้ดในโจทย์):

| รอบ | สิ่งที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|---|
| 1 | บรรทัด 5 `NameError: name 'date' is not defined` | ยังไม่ได้ import | `from datetime import date, timedelta` |
| 2 | บรรทัด 6 `TypeError: unsupported operand type(s) for +: 'datetime.date' and 'int'` | บวกเลขกับวันที่ตรง ๆ ไม่ได้ | `today + timedelta(days=1)` |
| 3 | บรรทัด 8 `NameError: name 'math' is not defined` | ยังไม่ได้ import | `import math` |
| 4 | รันหลายครั้ง ไม่เคยได้ข้าวผัด และบางครั้งบรรทัด 7 `IndexError` | ตำแหน่งในลิสต์คือ 0 ถึง 2 แต่สุ่ม 1 ถึง 3 | `random.choice(menus)` |

**สังเกต:**

- รอบที่ 3 อาจเจอ `IndexError` ก่อน `NameError` ก็ได้ ขึ้นกับการสุ่ม
- จุดที่ 4 รันครั้งเดียวอาจดูเหมือนถูก โปรแกรมที่สุ่มต้องรันหลายครั้งเสมอ
- แก้ด้วย `random.randint(0, 2)` ก็ได้ แต่ `choice` อ่านง่ายกว่า และไม่ต้องแก้เมื่อเพิ่มเมนู

---

## ข้อ 3 (ท้าทาย): จับฉลากของขวัญปีใหม่

ไฟล์ [solutions/13/gift.py](13/gift.py):

```python
import random
from datetime import date


def draw(names):
    order = names.copy()
    random.shuffle(order)
    pairs = []
    for i in range(len(order)):
        receiver = order[(i + 1) % len(order)]
        pairs.append((order[i], receiver))
    return pairs


names = ["กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"]
for giver, receiver in draw(names):
    print(f"{giver} ให้ของขวัญ {receiver}")

party = date(2026, 12, 30)
days = (party - date.today()).days
print(f"อีก {days} วันถึงงานเลี้ยง")
```

**แนวคิด:**

- **สลับแล้วต่อเป็นวง** คนที่ `i` ให้คนที่ `i + 1` จึงไม่มีใครได้ตัวเอง และทุกคนได้รับหนึ่งครั้ง
- **`(i + 1) % len(order)`** คนสุดท้ายคือ `i` เท่ากับ 3 ได้ 4 % 4 เป็น 0 จึงวนกลับไปให้คนแรก
- **`.copy()`** ไม่ให้ลิสต์ `names` ข้างนอกถูกสลับไปด้วย
- `for giver, receiver in ...` แตกค่าจากทูเพิลทีละคู่ เหมือนในบทที่ 08

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
