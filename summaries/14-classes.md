# สรุปบทที่ 14: แนะนำคลาสและออบเจกต์

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/14-classes.md)

![สรุปบทที่ 14](../images/14-classes.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/14-classes.pdf](../slides/14-classes.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/14-classes.md](../exercises/14-classes.md) |

---

## 1. คลาสกับออบเจกต์

| คำ | ความหมาย | ตัวอย่าง |
|---|---|---|
| คลาส | แม่พิมพ์ | `Card` |
| ออบเจกต์ | ชิ้นที่สร้างจากแม่พิมพ์ | `Card("กานดา")` |
| แอตทริบิวต์ | ข้อมูลในออบเจกต์ | `card.points` |
| เมธอด | ฟังก์ชันในคลาส | `card.add(4)` |

## 2. หน้าตาของคลาส

```python
class Card:
    def __init__(self, owner):
        self.owner = owner
        self.points = 0

    def add(self, cups):
        self.points += cups


card = Card("ใบเตย")
card.add(4)
print(card.points)    # 4
```

- `__init__` ขีดล่างสองตัว ทำงานตอนสร้างออบเจกต์
- เมธอดมี `self` เป็นพารามิเตอร์ตัวแรกเสมอ
- เก็บค่าในออบเจกต์ด้วย `self.ชื่อ`

## 3. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | วิธีแก้ |
|---|---|---|
| `def add(cups):` | `TypeError` ... `2 were given` | ใส่ `self` ตัวแรก |
| `points = 0` ใน `__init__` | `AttributeError` | `self.points = 0` |
| `def _init_` | `TypeError` ... `takes no arguments` | ขีดล่างสองตัว |
| `Card()` | `TypeError` ... `missing 1 required` | ส่งค่าให้ครบ |
| `print(card.info)` | `<bound method ...>` | `card.info()` |
| `card.Add(1)` | `AttributeError` | สะกดให้ตรง |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [คลาสและออบเจกต์เบื้องต้น](https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes)
- [เมธอดและ self](https://docs.python.org/3/tutorial/classes.html#method-objects)
- [ความหมายของคำว่า object](https://docs.python.org/3/glossary.html#term-object)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
