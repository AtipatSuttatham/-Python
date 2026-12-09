# สรุปบทที่ 13: โมดูลมาตรฐาน `random` `math` และ `datetime`

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/13-modules.md)

![สรุปบทที่ 13](../images/13-modules.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/13-modules.pdf](../slides/13-modules.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/13-modules.md](../exercises/13-modules.md) |

---

## 1. นำโมดูลมาใช้

```python
import math                       # เรียก math.ceil(2.3)
from datetime import date         # เรียก date.today()
```

อย่าตั้งชื่อไฟล์ว่า `random.py` `math.py` หรือ `datetime.py`

## 2. ฟังก์ชันที่ใช้บ่อย

| เขียน | ได้ |
|---|---|
| `random.randint(1, 6)` | สุ่ม 1 ถึง 6 รวม 6 |
| `random.choice(ลิสต์)` | สุ่มหยิบหนึ่งตัว |
| `random.shuffle(ลิสต์)` | สลับลิสต์เดิม ส่ง `None` กลับ |
| `math.ceil(2.3)` | `3` ปัดขึ้น |
| `math.floor(2.3)` | `2` ปัดลง |
| `math.sqrt(49)` | `7.0` |
| `date.today()` | วันที่วันนี้ |

## 3. นับวันและบวกวัน

```python
from datetime import date, timedelta

start = date(2026, 12, 9)
print((date(2027, 1, 18) - start).days)   # 40
print(start + timedelta(days=14))         # 2026-12-23
```

ปี ค.ศ. บวก 543 ได้ พ.ศ.

## 4. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | วิธีแก้ |
|---|---|---|
| ลืม `import random` | `NameError` | import ไว้บนสุด |
| `from math import sqrt` แล้วเรียก `math.sqrt` | `NameError` | เรียก `sqrt()` |
| ไฟล์ชื่อ `random.py` | `AttributeError` | เปลี่ยนชื่อไฟล์ |
| `menus[random.randint(0, 3)]` | บางครั้ง `IndexError` | `random.choice(menus)` |
| `วันที่ + 7` | `TypeError` | `+ timedelta(days=7)` |
| `date(2026, 2, 30)` | `ValueError` | ตรวจวันและเดือน |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [การใช้โมดูลและ import](https://docs.python.org/3/tutorial/modules.html#modules)
- [ฟังก์ชันสุ่มใน random](https://docs.python.org/3/library/random.html#random.randint)
- [วันที่และช่วงเวลาใน datetime](https://docs.python.org/3/library/datetime.html#available-types)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
