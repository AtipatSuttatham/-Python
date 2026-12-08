# สรุปบทที่ 12: อ่านและเขียนไฟล์ข้อความ

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/12-files.md)

![สรุปบทที่ 12](../images/12-files.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/12-files.pdf](../slides/12-files.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/12-files.md](../exercises/12-files.md) |

---

## 1. เขียน แล้วอ่าน

```python
with open("note.txt", "w", encoding="utf-8") as file:
    file.write("ซื้อนม\n")

with open("note.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

| โหมด | ใช้ทำอะไร | ถ้ามีไฟล์อยู่แล้ว | ถ้ายังไม่มีไฟล์ |
|---|---|---|---|
| `"r"` หรือไม่ใส่ | อ่าน | อ่านได้ | `FileNotFoundError` |
| `"w"` | เขียนใหม่ | **ล้างของเดิม** | สร้างให้ |
| `"a"` | เขียนต่อท้าย | เก็บของเดิมไว้ | สร้างให้ |

`with` ปิดไฟล์ให้เอง · ใส่ `encoding="utf-8"` ทุกครั้ง · `write()` ต้องใส่ `\n` เอง

## 2. แยกข้อมูลในบรรทัด

```python
line = "ลาเต้,55\n"
name, price = line.strip().split(",")
print(int(price) * 2)     # 110
```

ค่าที่อ่านจากไฟล์เป็นข้อความเสมอ ต้องใช้ `int()` ก่อนคำนวณ

## 3. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | วิธีแก้ |
|---|---|---|
| `file.write(45)` | `TypeError` | `file.write(f"{45}\n")` |
| ลืม `\n` | ข้อความติดกัน | ใส่ `\n` ท้ายทุกบรรทัด |
| ใช้ `"w"` ทั้งที่อยากเพิ่ม | ข้อมูลเดิมหาย | `"a"` |
| ชื่อไฟล์หรือโฟลเดอร์ผิด | `FileNotFoundError` | ตรวจชื่อและที่อยู่ไฟล์ |
| `file.read()` นอก `with` | `ValueError` | ย้ายเข้า `with` |
| ข้อมูลมี comma เกิน | `ValueError` | อย่าใช้ comma ในชื่อ |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [การอ่านและเขียนไฟล์](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [เมธอดของไฟล์](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects)
- [ฟังก์ชัน open() และโหมดต่าง ๆ](https://docs.python.org/3/builtins/functions.html#open)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
