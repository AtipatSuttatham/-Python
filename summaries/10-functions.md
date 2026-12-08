# สรุปบทที่ 10: ฟังก์ชัน

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/10-functions.md)

![สรุปบทที่ 10](../images/10-functions.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/10-functions.pdf](../slides/10-functions.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/10-functions.md](../exercises/10-functions.md) |

---

## 1. สร้าง เรียก ส่งกลับ

```python
def area(width, height):      # สร้าง
    return width * height     # ส่งกลับ

room = area(4, 3)             # เรียก ได้ 12
```

| `print()` | `return` |
|---|---|
| แสดงให้คนดู | ส่งค่าให้โปรแกรมใช้ต่อ |
| เก็บใส่ตัวแปรได้ `None` | เก็บใส่ตัวแปรได้ค่าจริง |

`return` แล้วฟังก์ชันจบทันที

## 2. ค่าเริ่มต้นและการระบุชื่อ

```python
def order(menu, cups=1, sweet=50):
    print(f"{menu} {cups} แก้ว หวาน {sweet}%")

order("ลาเต้")               # ใช้ค่าเริ่มต้น
order("ชาเย็น", sweet=25)     # ระบุชื่อ ข้าม cups
```

## 3. ขอบเขตตัวแปร

ตัวแปรในฟังก์ชันแยกจากข้างนอก แม้ชื่อเหมือนกัน · รับเข้าทางพารามิเตอร์ ส่งออกทาง `return`

## 4. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | วิธีแก้ |
|---|---|---|
| `show_line` | ไม่มีอะไรเกิดขึ้น | `show_line()` |
| เรียกก่อน `def` | `NameError` | ย้าย `def` ขึ้นบน |
| ส่งค่าไม่ครบ | `TypeError` | ส่งให้ครบตามพารามิเตอร์ |
| ใช้ `print` แทน `return` แล้วเอาไปบวก | `TypeError` | `return` |
| ใช้ตัวแปรภายในจากข้างนอก | `NameError` | เก็บค่าที่ส่งกลับ |
| `count += 1` กับตัวแปรข้างนอก | `UnboundLocalError` | รับเข้าและส่งกลับ |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [การสร้างฟังก์ชัน](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [ค่าเริ่มต้นของพารามิเตอร์](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [การระบุชื่อตอนเรียก](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
