# สรุปบทที่ 11: อ่าน error และ `try` / `except`

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/11-errors.md)

![สรุปบทที่ 11](../images/11-errors.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/11-errors.pdf](../slides/11-errors.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/11-errors.md](../exercises/11-errors.md) |

---

## 1. อ่าน error จากล่างขึ้นบน

1. บรรทัดล่างสุด: เกิดอะไร
2. `line` ตัวล่าง: พังที่ไหน
3. `line` ตัวบน: ใครเรียกมา

| ชื่อ | ความหมาย |
|---|---|
| `NameError` | ไม่รู้จักชื่อนี้ |
| `TypeError` | ชนิดข้อมูลใช้ด้วยกันไม่ได้ หรือส่งค่าไม่ครบ |
| `ValueError` | ชนิดถูก แต่ค่าใช้ไม่ได้ |
| `IndexError` | ลิสต์ไม่มีตำแหน่งนี้ |
| `KeyError` | ดิกชันนารีไม่มี key นี้ |
| `ZeroDivisionError` | หารด้วยศูนย์ |

ไม่มี error แต่ผลลัพธ์ผิด ให้ใส่ `print()` ตรวจค่าทีละรอบ

## 2. ถามจนกว่าจะได้ตัวเลข

```python
while True:
    try:
        cups = int(input("กี่แก้ว: "))
    except ValueError:
        print("พิมพ์ตัวเลขเท่านั้น")
    else:
        break
print(f"รับ {cups} แก้ว")
```

| ส่วน | ทำเมื่อไร |
|---|---|
| `try` | ลองทำเสมอ พังแล้วข้ามบรรทัดที่เหลือ |
| `except` | เกิด error ชนิดที่ระบุ |
| `else` | `try` ผ่านโดยไม่มี error |

ตรวจก่อนได้ใช้ `if` · ต้องลองก่อนถึงรู้ใช้ `try` · เขียนผิดเองให้แก้โค้ด

## 3. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | วิธีแก้ |
|---|---|---|
| มี `try` ไม่มี `except` | `SyntaxError` | เติม `except` |
| ใช้ `except TypeError` กับ `int("สอง")` | `ValueError` | `except ValueError` |
| `int()` อยู่นอก `try` | `ValueError` | ย้ายเข้า `try` |
| ใช้ตัวแปรที่ไม่ได้ค่า | `NameError` | ย้ายไปไว้ใน `else` |
| `except Valueerror` | `NameError` | `ValueError` |
| `except:` เปล่า ๆ | จุดผิดถูกซ่อน | ระบุชนิดเสมอ |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ข้อผิดพลาดและการอ่านข้อความ error](https://docs.python.org/3/tutorial/errors.html#exceptions)
- [การจัดการด้วย try และ except](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)
- [รายชื่อ error ใน Python](https://docs.python.org/3/builtins/exceptions.html#concrete-exceptions)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
