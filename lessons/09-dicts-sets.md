# บทที่ 09: ดิกชันนารีและเซ็ต

## เป้าหมายของบทนี้

หลังจบบทนี้ คุณจะ:

- เก็บข้อมูลเป็นคู่ key กับ value และหยิบด้วยชื่อแทนตำแหน่ง
- เพิ่ม แก้ ลบ และวนลูปในดิกชันนารี
- นับจำนวนของแต่ละอย่างด้วย `get()`
- ใช้เซ็ตตัดค่าซ้ำและเปรียบเทียบสองกลุ่ม

## ต้องรู้อะไรก่อน

- บทที่ 07: ลูป `for` และ `while`
- บทที่ 08: ลิสต์ ทูเพิล และการแตกค่า

---

## เนื้อหา

### 1. ดิกชันนารี: หยิบด้วยชื่อ

ถ้าเก็บราคาไว้ในลิสต์ `[45, 35, 50]` เราต้องจำเองว่าตำแหน่ง 0 คือลาเต้ **ดิกชันนารี (dictionary)** แก้ปัญหานี้ เหมือนสมุดรายชื่อ: เปิดหาชื่อ แล้วได้ข้อมูลของชื่อนั้น

ไฟล์ [examples/09/price_dict.py](../examples/09/price_dict.py):

```python
prices = {"ลาเต้": 45, "ชาเย็น": 35, "โกโก้": 50}
print(prices["ลาเต้"])
print(len(prices))
print("ชาเย็น" in prices)
print(45 in prices)
```

ผลลัพธ์:

```
45
3
True
False
```

- เขียนใน `{ }` แต่ละคู่คือ `key: value` คั่นแต่ละคู่ด้วย comma
- หยิบด้วย `prices["ลาเต้"]` ใส่ **key** ในวงเล็บเหลี่ยม
- `len()` นับจำนวนคู่
- `in` ค้นเฉพาะ **key** ไม่ค้น value ดังนั้น `45 in prices` จึงได้ `False`
- key ซ้ำกันไม่ได้ แต่ value ซ้ำได้

### 2. เพิ่ม แก้ และลบ

ไฟล์ [examples/09/change_dict.py](../examples/09/change_dict.py):

```python
stock = {"นม": 4, "ไข่": 12}
stock["กาแฟ"] = 2
stock["นม"] = 6
stock["ไข่"] -= 3
print(stock)
stock.pop("กาแฟ")
print(stock)
```

ผลลัพธ์:

```
{'นม': 6, 'ไข่': 9, 'กาแฟ': 2}
{'นม': 6, 'ไข่': 9}
```

การเพิ่มกับการแก้ **เขียนเหมือนกัน** ถ้ายังไม่มี key นี้คือเพิ่ม ถ้ามีแล้วคือแก้ ส่วน `pop(key)` ลบคู่นั้นออก

### 3. key ที่ไม่มี และ `get()`

หยิบ key ที่ไม่มีจะได้ `KeyError` ป้องกันได้สองวิธี

ไฟล์ [examples/09/lookup.py](../examples/09/lookup.py):

```python
prices = {"ลาเต้": 45, "ชาเย็น": 35, "โกโก้": 50}
name = input("เมนู: ").strip()
if name in prices:
    print(f"{name} {prices[name]} บาท")
else:
    print(f"ไม่มี {name}")
print(prices.get(name, 0))
```

ตัวอย่างการรัน:

```
เมนู: มัทฉะ
ไม่มี มัทฉะ
0
```

| เขียน | ถ้ามี key | ถ้าไม่มี key |
|---|---|---|
| `prices[name]` | ได้ value | `KeyError` |
| `prices.get(name)` | ได้ value | ได้ `None` |
| `prices.get(name, 0)` | ได้ value | ได้ `0` ที่เราเตรียมไว้ |

ใช้ `if ... in` เมื่อต้องทำคนละอย่าง ใช้ `get()` เมื่ออยากได้ค่าสำรอง

### 4. วนลูปในดิกชันนารี

ไฟล์ [examples/09/stock_loop.py](../examples/09/stock_loop.py):

```python
stock = {"นม": 6, "ไข่": 9, "กาแฟ": 1}
for name, amount in stock.items():
    print(f"{name} เหลือ {amount}")
    if amount < 3:
        print(f"ต้องซื้อ {name} เพิ่ม")
```

ผลลัพธ์:

```
นม เหลือ 6
ไข่ เหลือ 9
กาแฟ เหลือ 1
ต้องซื้อ กาแฟ เพิ่ม
```

- `for name in stock:` ได้แค่ key
- `for name, amount in stock.items():` ได้ทั้ง key และ value โดยแตกค่าเหมือนทูเพิลในบทที่ 08

### 5. นับจำนวนของแต่ละอย่าง

ไฟล์ [examples/09/count_votes.py](../examples/09/count_votes.py):

```python
votes = ["แมว", "หมา", "แมว", "ปลา", "แมว"]
counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1
print(counts)
```

ผลลัพธ์:

```
{'แมว': 3, 'หมา': 1, 'ปลา': 1}
```

| รอบ | `vote` | `counts.get(vote, 0)` | บวก 1 แล้วเก็บ |
|---|---|---|---|
| 1 | แมว | 0 (ยังไม่มี) | แมว 1 |
| 2 | หมา | 0 (ยังไม่มี) | หมา 1 |
| 3 | แมว | 1 | แมว 2 |
| 4 | ปลา | 0 (ยังไม่มี) | ปลา 1 |
| 5 | แมว | 2 | แมว 3 |

ถ้าเขียน `counts[vote] += 1` ตั้งแต่แรกจะได้ `KeyError` เพราะรอบแรกยังไม่มี key ให้บวก

### 6. เซ็ต: ไม่มีค่าซ้ำ

**เซ็ต (set)** เก็บหลายค่าโดยไม่ซ้ำกัน เหมือนตราปั๊มที่ข้อมือหน้างาน ปั๊มแล้วจะเดินเข้าออกกี่รอบก็นับเป็นหนึ่งคน

ไฟล์ [examples/09/unique_names.py](../examples/09/unique_names.py):

```python
visits = ["กานดา", "วิทย์", "กานดา", "ใบเตย"]
people = set(visits)
print(len(visits))
print(len(people))
people.add("วิทย์")
people.add("ต้นน้ำ")
print(len(people))
```

ผลลัพธ์:

```
4
3
4
```

- `set(ลิสต์)` ตัดค่าซ้ำออก
- `add()` เพิ่มค่า ถ้ามีอยู่แล้วจะไม่เกิดอะไรขึ้น
- เซ็ต **ไม่มีตำแหน่ง** หยิบด้วย `[0]` ไม่ได้ และลำดับตอนแสดงผลอาจเปลี่ยนทุกครั้งที่รัน อยากได้ลำดับแน่นอนใช้ `sorted()`
- เซ็ตว่างต้องเขียน `set()` เพราะ `{}` คือดิกชันนารีว่าง

### 7. เปรียบเทียบสองเซ็ต

ไฟล์ [examples/09/compare_sets.py](../examples/09/compare_sets.py):

```python
monday = {"กานดา", "วิทย์", "ใบเตย"}
tuesday = {"วิทย์", "ใบเตย", "ต้นน้ำ"}
print(len(monday & tuesday))
print(len(monday | tuesday))
print(monday - tuesday)
print(tuesday - monday)
```

ผลลัพธ์:

```
2
4
{'กานดา'}
{'ต้นน้ำ'}
```

| เขียน | ความหมาย |
|---|---|
| `a & b` | อยู่ในทั้งสองเซ็ต |
| `a \| b` | รวมทั้งหมด ไม่นับซ้ำ |
| `a - b` | อยู่ใน a แต่ไม่อยู่ใน b สลับข้างแล้วผลเปลี่ยน |

### 8. เลือกใช้อะไรดี

| ชนิด | เขียน | ใช้เมื่อ |
|---|---|---|
| ลิสต์ | `[1, 2]` | มีลำดับ เพิ่มลดได้ |
| ทูเพิล | `(1, 2)` | ข้อมูลชุดที่ตายตัว |
| ดิกชันนารี | `{"a": 1}` | หาข้อมูลด้วยชื่อ |
| เซ็ต | `{1, 2}` | ไม่เอาค่าซ้ำ หรือเทียบสองกลุ่ม |

### 9. รวมทุกอย่าง: ตะกร้าที่นับจำนวนแก้ว

ไฟล์ [examples/09/cart.py](../examples/09/cart.py):

```python
prices = {"ลาเต้": 45, "ชาเย็น": 35, "โกโก้": 50}
cart = {}
while True:
    name = input("เมนู (Enter เพื่อจบ): ").strip()
    if name == "":
        break
    if name not in prices:
        print("ไม่มีเมนูนี้")
        continue
    cart[name] = cart.get(name, 0) + 1

total = 0
for name, cups in cart.items():
    cost = prices[name] * cups
    print(f"{name} {cups} แก้ว {cost} บาท")
    total += cost
print(f"รวม {total} บาท")
```

ตัวอย่างการรัน:

```
เมนู (Enter เพื่อจบ): ลาเต้
เมนู (Enter เพื่อจบ): มัทฉะ
ไม่มีเมนูนี้
เมนู (Enter เพื่อจบ): โกโก้
เมนู (Enter เพื่อจบ): ลาเต้
เมนู (Enter เพื่อจบ): 
ลาเต้ 2 แก้ว 90 บาท
โกโก้ 1 แก้ว 50 บาท
รวม 140 บาท
```

มีดิกชันนารีสองตัวที่ใช้ key ชุดเดียวกัน: `prices` เก็บราคา `cart` เก็บจำนวนแก้ว ตอนคิดเงินจึงใช้ชื่อเดียวหยิบได้ทั้งสองตัว

---

## ข้อผิดพลาดที่พบบ่อย

### 1. หยิบ key ที่ไม่มี

```python
prices = {"ลาเต้": 45}
print(prices["มัทฉะ"])
```

```
KeyError: 'มัทฉะ'
```

**วิธีแก้:** ตรวจด้วย `in` ก่อน หรือใช้ `prices.get("มัทฉะ", 0)`

### 2. ใส่เครื่องหมายคำพูดครอบชื่อตัวแปร

```python
prices = {"ลาเต้": 45}
name = "ลาเต้"
print(prices["name"])
```

```
KeyError: 'name'
```

**สาเหตุ:** `"name"` คือข้อความคำว่า name ไม่ใช่ตัวแปร
**วิธีแก้:** `prices[name]`

### 3. ใช้ comma แทน `:`

```python
stock = {"นม": 4, "ไข่", 12}
```

```
SyntaxError: ':' expected after dictionary key
```

**วิธีแก้:** `{"นม": 4, "ไข่": 12}`

### 4. ใช้ `append()` กับดิกชันนารี

```python
stock = {"นม": 4}
stock.append("ไข่")
```

```
AttributeError: 'dict' object has no attribute 'append'
```

**วิธีแก้:** `stock["ไข่"] = 12`

### 5. ลืม `.items()`

```python
stock = {"กาแฟ": 1, "ขนมปัง": 2}
for name, amount in stock:
    print(name, amount)
```

```
ValueError: too many values to unpack (expected 2)
```

**สาเหตุ:** ได้แค่ key แล้ว Python พยายามแตกตัวอักษรของ key ใส่ตัวแปรสองตัว
**วิธีแก้:** `for name, amount in stock.items():`

### 6. หยิบเซ็ตด้วยตำแหน่ง

```python
people = {"กานดา", "วิทย์"}
print(people[0])
```

```
TypeError: 'set' object is not subscriptable
```

**วิธีแก้:** วนลูปด้วย `for` หรือแปลงเป็นลิสต์ด้วย `sorted(people)` ก่อน

---

## ลองทำดู (แบบฝึกหัด)

โจทย์อยู่ในไฟล์ [exercises/09-dicts-sets.md](../exercises/09-dicts-sets.md)

- **ข้อ 1 (ง่าย):** ทายผลลัพธ์ 6 ชุด
- **ข้อ 2 (ปานกลาง):** ซ่อมโปรแกรมห้องยืมอุปกรณ์กีฬาที่มีจุดผิด 4 จุด
- **ข้อ 3 (ท้าทาย):** โปรแกรมเช็กชื่อเข้าค่าย

ทำให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/09-dicts-sets.md)

---

## สรุป

- ดิกชันนารีเก็บเป็นคู่ `key: value` หยิบด้วย key
- `d[key] = value` ใช้ทั้งเพิ่มและแก้
- `get(key, 0)` ได้ค่าสำรองแทน `KeyError` เหมาะกับการนับ
- วนทั้ง key และ value ใช้ `.items()`
- เซ็ตไม่มีค่าซ้ำและไม่มีตำแหน่ง ใช้ `&` `|` `-` เปรียบเทียบสองกลุ่ม

บทต่อไป: **บทที่ 10 — ฟังก์ชัน**

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ดิกชันนารี](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [เซ็ต](https://docs.python.org/3/tutorial/datastructures.html#sets)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
