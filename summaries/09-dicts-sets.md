# สรุปบทที่ 09: ดิกชันนารีและเซ็ต

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/09-dicts-sets.md)

![สรุปบทที่ 09](../images/09-dicts-sets.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/09-dicts-sets.pdf](../slides/09-dicts-sets.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| แบบฝึกหัด | [exercises/09-dicts-sets.md](../exercises/09-dicts-sets.md) |

---

## 1. ดิกชันนารี

```python
prices = {"ลาเต้": 45, "ชาเย็น": 35}
prices["ลาเต้"]            # 45
prices["โกโก้"] = 50       # เพิ่ม
prices["ลาเต้"] = 48       # แก้
prices.pop("ชาเย็น")       # ลบ
"ลาเต้" in prices          # True ค้นเฉพาะ key
```

| เขียน | ถ้าไม่มี key |
|---|---|
| `d[key]` | `KeyError` |
| `d.get(key)` | `None` |
| `d.get(key, 0)` | `0` |

## 2. วนลูปและนับ

```python
for name, price in prices.items():
    print(name, price)

counts = {}
for vote in ["แมว", "หมา", "แมว"]:
    counts[vote] = counts.get(vote, 0) + 1
```

## 3. เซ็ต

ไม่มีค่าซ้ำ ไม่มีตำแหน่ง · เซ็ตว่างคือ `set()` เพราะ `{}` คือดิกชันนารี

| เขียน | ความหมาย |
|---|---|
| `set(ลิสต์)` | ตัดค่าซ้ำ |
| `a & b` | อยู่ในทั้งสอง |
| `a \| b` | รวมทั้งหมด |
| `a - b` | อยู่ใน a แต่ไม่อยู่ใน b |

## 4. จุดผิดที่เจอบ่อย

| โค้ดที่ผิด | ผล | แก้เป็น |
|---|---|---|
| `prices["มัทฉะ"]` | `KeyError` | `prices.get("มัทฉะ", 0)` |
| `prices["name"]` | `KeyError` | `prices[name]` |
| `{"ไข่", 12}` ปนกับคู่ `:` | `SyntaxError` | `{"ไข่": 12}` |
| `stock.append("ไข่")` | `AttributeError` | `stock["ไข่"] = 12` |
| `for a, b in stock:` | `ValueError` | `stock.items()` |
| `people[0]` เมื่อเป็นเซ็ต | `TypeError` | `sorted(people)[0]` |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ดิกชันนารี](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [เซ็ต](https://docs.python.org/3/tutorial/datastructures.html#sets)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
