# สรุปบทที่ 02: ตัวแปรและชนิดข้อมูล

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/02-variables-and-types.md)

![สรุปบทที่ 02](../images/02-variables-and-types.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/02-variables-and-types.pdf](../slides/02-variables-and-types.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/02-variables-and-types.md](../exercises/02-variables-and-types.md) |

---

## 1. ตัวแปรคือกล่องที่มีป้ายชื่อ

```python
latte_price = 45
cups = 3
print("รวม", latte_price * cups, "บาท")   # รวม 135 บาท
```

- `=` แปลว่า **ใส่ค่าทางขวาลงในตัวแปรทางซ้าย** ไม่ใช่ "เท่ากับ"
- เรียกตัวแปรโดยไม่ใส่ `" "` — `print("latte_price")` จะได้คำว่า `latte_price`
- ต้องสร้างก่อนใช้ ไม่อย่างนั้นได้ `NameError`

## 2. ตั้งชื่อตัวแปร

| กฎ | ใช้ได้ | ใช้ไม่ได้ |
|---|---|---|
| ตัวอักษร ตัวเลข `_` | `price_2` | `price-2` |
| ห้ามขึ้นต้นด้วยตัวเลข | `second_price` | `2nd_price` |
| ห้ามเว้นวรรค | `my_price` | `my price` |
| ห้ามซ้ำคำสงวน | `class_name` | `class` |

ธรรมเนียม: ภาษาอังกฤษตัวเล็กแบบ **snake_case** และบอกว่าเก็บอะไร · `price` กับ `Price` เป็นคนละตัว

## 3. เปลี่ยนค่าในตัวแปร

```python
croissants = 20
croissants = croissants - 6   # ทำฝั่งขวาก่อน: 20 - 6 = 14 แล้วใส่กลับ
```

- ค่าใหม่แทนที่ค่าเดิม
- ตัวแปรเก็บ **ผลลัพธ์** ไม่ได้จำสูตร: `a = 5` → `b = a + 2` → `a = 10` แล้ว `b` ยังเป็น `7`

## 4. ชนิดข้อมูล 4 ชนิดแรก

| ชนิด | เก็บอะไร | ตัวอย่าง |
|---|---|---|
| `int` | จำนวนเต็ม | `3` `-12` `1_000_000` |
| `float` | ทศนิยม | `0.25` `45.0` |
| `str` | ข้อความใน `" "` | `"ลาเต้"` `"45"` |
| `bool` | จริงหรือเท็จ | `True` `False` |

- ตรวจชนิดด้วย `type()` เช่น `print(type(3))` ได้ `<class 'int'>`
- `int` คำนวณกับ `float` ได้ `float` · `0.1 + 0.2` ได้ `0.30000000000000004`
- `"45" + "45"` ได้ `4545` (ต่อข้อความ) · `"ราคา" + 45` ได้ `TypeError`
- `True` `False` ขึ้นต้นตัวใหญ่ ไม่มี `" "`

## 5. Error ที่เจอบ่อย

| Error | สาเหตุ | วิธีแก้ |
|---|---|---|
| `NameError: name 'late_price'` | สะกดผิด หรือใช้ก่อนสร้าง | สะกดให้ตรง กำหนดค่าไว้ก่อน |
| `invalid decimal literal` | ชื่อขึ้นต้นด้วยตัวเลข | `price_2` |
| `invalid syntax` | ชื่อมีเว้นวรรค หรือเป็นคำสงวน | `my_price` `class_name` |
| `NameError: name 'true'` | `true` ตัวเล็ก | `True` |
| `can only concatenate str` | `+` ระหว่างข้อความกับตัวเลข | ใช้ `,` แทน |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ตัวเลขและข้อความเบื้องต้น](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator)
- [ฟังก์ชัน type()](https://docs.python.org/3/builtins/functions.html#type)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
