# สรุปบทที่ 07: ลูป for และ while

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/07-loops.md)

![สรุปบทที่ 07](../images/07-loops.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/07-loops.pdf](../slides/07-loops.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/07-loops.md](../exercises/07-loops.md) |

---

## 1. `for` รู้จำนวนรอบ

| เขียน | ได้เลข |
|---|---|
| `range(5)` | 0 1 2 3 4 |
| `range(1, 6)` | 1 2 3 4 5 |
| `range(0, 10, 2)` | 0 2 4 6 8 |
| `range(5, 0, -1)` | 5 4 3 2 1 |

ไม่รวมตัวหยุดเสมอ · `for letter in "ABC":` หยิบทีละตัวอักษร

## 2. สะสมยอด

```python
total = 0                  # ก่อนลูป
for i in range(1, 5):
    total += i             # ในลูป
print(total)               # 10
```

## 3. `while` ไม่รู้จำนวนรอบ

```python
n = 3                      # 1. ค่าเริ่มต้น
while n > 0:               # 2. เงื่อนไข
    print(n)
    n -= 1                 # 3. เปลี่ยนค่า
```

ลืมข้อ 3 ลูปไม่จบ กด Ctrl + C เพื่อหยุด

## 4. `break` และ `continue`

| คำสั่ง | ทำอะไร |
|---|---|
| `break` | ออกจากลูปทันที |
| `continue` | ข้ามส่วนที่เหลือของรอบนี้ ไปรอบถัดไป |

`while True:` คู่กับ `break` ใช้ถามไปเรื่อย ๆ จนกว่าผู้ใช้จะสั่งจบ

## 5. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | แก้เป็น |
|---|---|---|
| `while` ไม่เปลี่ยนค่า | ลูปไม่หยุด | `n -= 1` ในบล็อก |
| `range(1, 7)` อยากได้ 7 วัน | ได้แค่ 6 | `range(1, 8)` |
| `total = 0` ในลูป | ได้แค่รอบสุดท้าย | ย้ายไปก่อนลูป |
| `range("3")` | `TypeError` | แปลงด้วย `int()` |
| `for i in 5:` | `TypeError` | `range(5)` |
| `range(5, 0)` | ไม่ทำงานเลย | `range(5, 0, -1)` |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [คำสั่ง for](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [ฟังก์ชัน range()](https://docs.python.org/3/tutorial/controlflow.html#the-range-function)
- [break และ continue](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
