# สรุปบทที่ 05: สตริง

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/05-strings.md)

![สรุปบทที่ 05](../images/05-strings.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/05-strings.pdf](../slides/05-strings.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/05-strings.md](../exercises/05-strings.md) |

---

## 1. f-string

```python
name = "กานดา"
cups = 3
print(f"คุณ{name} ยอดรวม {cups * 45} บาท")   # คุณกานดา ยอดรวม 135 บาท
```

ใส่ `f` หน้าเครื่องหมายคำพูด · เขียนตัวแปรหรือการคำนวณใน `{ }` · ไม่ต้องใช้ `str()`

## 2. จัดรูปแบบตัวเลข

| รูปแบบ | ความหมาย | `1234.5` แสดงเป็น |
|---|---|---|
| `:.2f` | ทศนิยม 2 ตำแหน่ง | `1234.50` |
| `:,` | comma คั่นหลักพัน | `1,234.5` |
| `:,.2f` | ทั้งสองอย่าง | `1,234.50` |

## 3. ตำแหน่งและการตัด

`code = "LATTE-045"`

| โค้ด | ผล | หมายเหตุ |
|---|---|---|
| `len(code)` | `9` | ความยาว |
| `code[0]` | `L` | เริ่มนับจาก 0 |
| `code[-1]` | `5` | ตัวสุดท้าย |
| `code[:5]` | `LATTE` | หยุดก่อนตำแหน่ง 5 |
| `code[6:]` | `045` | ไปจนจบ ยังเป็น `str` |

## 4. เมธอด

| โค้ด | ทำอะไร |
|---|---|
| `s.strip()` | ตัดเว้นวรรคหน้าหลัง |
| `s.upper()` `s.lower()` | ตัวใหญ่ ตัวเล็ก |
| `s.replace("a", "b")` | แทนที่ทุกจุด |
| `s.count("a")` | นับ |
| `"a" in s` | มีอยู่ไหม ได้ `bool` (ไม่ใช่เมธอด) |

เมธอดไม่แก้สตริงเดิม ต้องเก็บผล: `s = s.strip()`

```python
is_member = input("เป็นสมาชิกไหม (y/n): ").strip().lower() == "y"
```

## 5. Error ที่เจอบ่อย

| โค้ดที่ผิด | ผล | แก้เป็น |
|---|---|---|
| `"สวัสดี {name}"` | ไม่มี error ได้ `{name}` | `f"..."` |
| `city.upper()` ไม่เก็บผล | ไม่มี error ค่าเดิม | `city = city.upper()` |
| `"cha"[3]` | `IndexError` | `[-1]` |
| `word[0] = "C"` | `TypeError` | `word = "C" + word[1:]` |
| `f"{'45':.2f}"` | `ValueError` | แปลงด้วย `float()` ก่อน |
| `word.Upper()` | `AttributeError` | `upper()` |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ข้อความเบื้องต้น](https://docs.python.org/3/tutorial/introduction.html#text)
- [เมธอดของสตริง](https://docs.python.org/3/builtins/stdtypes.html#string-methods)
- [f-string](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
