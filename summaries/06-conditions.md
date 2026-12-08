# สรุปบทที่ 06: เงื่อนไข ตัดสินใจด้วย if

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/06-conditions.md)

![สรุปบทที่ 06](../images/06-conditions.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/06-conditions.pdf](../slides/06-conditions.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/06-conditions.md](../exercises/06-conditions.md) |

---

## 1. โครงสร้าง

```python
points = 250
if points >= 500:
    level = "ทอง"
elif points >= 200:
    level = "เงิน"
else:
    level = "ทั่วไป"
print(level)   # เงิน
```

- ท้าย `if` `elif` `else` ต้องมี `:`
- บล็อกข้างในย่อหน้า 4 เว้นวรรค บรรทัดที่กลับมาชิดซ้ายอยู่นอกเงื่อนไข
- `else` ไม่มีเงื่อนไข คือกรณีที่เหลือทั้งหมด

## 2. ตรวจจากบนลงล่าง

| เขียนแบบ | ทำกี่ทาง | เหมาะกับ |
|---|---|---|
| `if` / `elif` / `else` | ทางแรกที่จริงทางเดียว | ระดับสมาชิก ช่วงราคา |
| `if` หลายตัว | ทุกข้อที่จริง | ของแถมหลายอย่าง |

ใช้ `>=` เรียงจากมากไปน้อย · ใช้ `<=` เรียงจากน้อยไปมาก

## 3. รวมเงื่อนไข

```python
if age <= 3 or age >= 60:
    print("เข้าฟรี")
elif is_student and age <= 22:
    print("ค่าเข้า 60 บาท")
```

`if` ซ้อน `if` ได้ แต่ถ้าใช้ `elif` หรือ `and` แทนได้จะอ่านง่ายกว่า

## 4. ทดสอบ

เงื่อนไข `>= 200` ให้ลอง `199` `200` `201` · รันให้ครบทุกทาง รวมถึง `else`

## 5. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | แก้เป็น |
|---|---|---|
| `if x > 5` | `SyntaxError` | ใส่ `:` |
| `else if` | `SyntaxError` | `elif` |
| ไม่ย่อหน้า | `IndentationError` | ย่อหน้า 4 เว้นวรรค |
| `if x = 5:` | `SyntaxError` | `==` |
| `a == "y" or "Y"` | ไม่มี error จริงเสมอ | `a == "y" or a == "Y"` |
| `>= 50` อยู่บน `>= 500` | ไม่มี error ค่าผิด | เงื่อนไขที่เข้ายากไว้บนสุด |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [คำสั่ง if](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [การเปรียบเทียบ](https://docs.python.org/3/builtins/stdtypes.html#comparisons)
- [and, or, not](https://docs.python.org/3/builtins/stdtypes.html#boolean-operations-and-or-not)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
