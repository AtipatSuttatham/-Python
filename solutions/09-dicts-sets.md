# เฉลย บทที่ 09: ดิกชันนารีและเซ็ต

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย การติดแล้วหาทางออกเองคือวิธีเรียนเขียนโปรแกรมที่ได้ผลที่สุด

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

ไฟล์ [solutions/09/predict.py](09/predict.py)

| ชุด | ผล | เหตุผล |
|---|---|---|
| 1 | `2` | หยิบ value ของ key `"y"` |
| 2 | `3 5` | แก้ `x` เป็น 5 และเพิ่ม `z` จึงมี 3 คู่ |
| 3 | `0 True False` | ไม่มี `q` จึงได้ค่าสำรอง และ 2 เป็น value ไม่ใช่ key |
| 4 | `{'n': 2, 'o': 2}` | นับตัวอักษรในคำว่า noon |
| 5 | `2` | ตัดค่าซ้ำแล้วเหลือ 3 กับ 1 |
| 6 | `2 {1}` | อยู่ทั้งสองเซ็ตคือ 2 กับ 3 และมี 1 ตัวเดียวที่อยู่แค่ใน `c` |

---

## ข้อ 2 (ปานกลาง): ซ่อมโปรแกรมห้องยืมอุปกรณ์กีฬา

ไฟล์ [solutions/09/sport_room.py](09/sport_room.py):

```python
stock = {"ลูกบอล": 5, "ไม้แบด": 8}
stock["เชือก"] = 3

name = input("ยืมอะไร: ").strip()
if name in stock:
    stock[name] -= 1
else:
    print(f"ไม่มี {name}")

for item, amount in stock.items():
    print(f"{item} เหลือ {amount}")
```

**จุดผิดตามลำดับที่เจอ** (เลขบรรทัดนับตามโค้ดในโจทย์):

| รอบ | บรรทัด | สิ่งที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|---|---|
| 1 | 2 | `SyntaxError: ':' expected after dictionary key` | ใช้ comma คั่นระหว่าง key กับ value | `"ไม้แบด": 8` |
| 2 | 3 | `AttributeError: 'dict' object has no attribute 'append'` | ดิกชันนารีไม่มี `append()` | `stock["เชือก"] = 3` |
| 3 | 7 | `KeyError: 'name'` | ใส่เครื่องหมายคำพูดครอบชื่อตัวแปร | `stock[name]` |
| 4 | 11 | `ValueError: too many values to unpack (expected 2)` | วนแล้วได้แค่ key | `stock.items()` |

**สังเกต:** ถ้าทดสอบด้วย `ว่าว` อย่างเดียว จะไม่เจอจุดผิดที่ 3 เลย เพราะโปรแกรมไปทาง `else` ต้องทดสอบให้ครบทุกทางเหมือนที่เรียนในบทที่ 06

---

## ข้อ 3 (ท้าทาย): เช็กชื่อเข้าค่าย

ไฟล์ [solutions/09/camp_check.py](09/camp_check.py):

```python
members = {"กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"}
counts = {}

while True:
    name = input("ชื่อ (Enter เพื่อจบ): ").strip()
    if name == "":
        break
    if name not in members:
        print("ไม่มีชื่อในค่าย")
        continue
    counts[name] = counts.get(name, 0) + 1

for name, times in counts.items():
    print(f"{name} เช็กชื่อ {times} ครั้ง")

missing = members - set(counts)
if len(missing) == 0:
    print("มาครบทุกคน")
for name in sorted(missing):
    print(f"ยังไม่มา {name}")
```

**แนวคิด:**

- **เซ็ตเก็บว่าใครควรมา ดิกชันนารีเก็บว่าใครมากี่ครั้ง**
- **`members - set(counts)`** คือสมาชิกทั้งหมด ลบคนที่มาแล้ว เหลือคนที่ยังไม่มา ไม่ต้องวนเทียบเอง
- **`sorted(missing)`** ทำให้ลำดับเหมือนเดิมทุกครั้ง เพราะเซ็ตไม่มีลำดับแน่นอน Python เรียงตามรหัสตัวอักษร ต้นน้ำจึงมาก่อนใบเตย
- ถ้ามาครบ `missing` จะว่าง ลูปสุดท้ายจึงไม่ทำงาน ไม่ต้องใช้ `else`

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
