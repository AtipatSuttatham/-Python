# บทที่ 10: ฟังก์ชัน

## เป้าหมายของบทนี้

หลังจบบทนี้ คุณจะ:

- สร้างฟังก์ชันด้วย `def` และเรียกใช้ซ้ำได้
- ส่งข้อมูลเข้าไปทางพารามิเตอร์ และตั้งค่าเริ่มต้นได้
- รับผลลัพธ์ด้วย `return` และบอกได้ว่าต่างจาก `print()` อย่างไร
- อธิบายได้ว่าตัวแปรในฟังก์ชันกับนอกฟังก์ชันแยกกัน

## ต้องรู้อะไรก่อน

- บทที่ 06: เงื่อนไข `if`
- บทที่ 07: ลูป `for` และ `while`
- บทที่ 08: การแตกค่าจากทูเพิล

---

## เนื้อหา

### 1. สร้างและเรียกฟังก์ชัน

คุณใช้ฟังก์ชันมาตั้งแต่บทแรกแล้ว `print()` และ `len()` คือฟังก์ชันที่ Python ทำไว้ให้ บทนี้เราจะทำเอง

**ฟังก์ชัน (function)** คือโค้ดชุดหนึ่งที่เราตั้งชื่อไว้ เหมือนสูตรเครื่องดื่มติดผนังร้าน เขียนสูตรครั้งเดียว แล้วสั่งด้วยชื่อกี่ครั้งก็ได้

ไฟล์ [examples/10/show_line.py](../examples/10/show_line.py):

```python
def show_line():
    print("-" * 20)


show_line()
print("ร้านกาแฟบ้านสวน")
show_line()
```

ผลลัพธ์:

```
--------------------
ร้านกาแฟบ้านสวน
--------------------
```

- `def ชื่อ():` คือการ **สร้าง** Python จำไว้ แต่ยังไม่ทำโค้ดข้างใน
- `ชื่อ()` คือการ **เรียก** ให้ทำงาน ต้องมีวงเล็บเสมอ
- โค้ดของฟังก์ชันต้องย่อหน้า เหมือนใน `if` และ `for`
- ต้องสร้างก่อนเรียก
- ข้อดี: อยากเปลี่ยนเส้นให้ยาวขึ้น แก้ที่เดียว เปลี่ยนทุกจุดที่เรียก

นิยมเว้นสองบรรทัดว่างหลังฟังก์ชัน เพื่อให้อ่านง่าย ไม่เว้นก็รันได้

### 2. พารามิเตอร์: ส่งข้อมูลเข้าไป

ไฟล์ [examples/10/call_queue.py](../examples/10/call_queue.py):

```python
def call_queue(name, drink):
    print(f"คุณ{name} {drink}ได้แล้วครับ")


call_queue("กานดา", "ลาเต้")
call_queue("วิทย์", "โกโก้")
```

ผลลัพธ์:

```
คุณกานดา ลาเต้ได้แล้วครับ
คุณวิทย์ โกโก้ได้แล้วครับ
```

- **พารามิเตอร์ (parameter)** คือชื่อที่เตรียมไว้ในวงเล็บของ `def` ที่นี่คือ `name` กับ `drink`
- **อาร์กิวเมนต์ (argument)** คือค่าจริงที่ส่งไปตอนเรียก เช่น `"กานดา"`
- ค่าจับคู่ **ตามลำดับ** ถ้าสลับเป็น `call_queue("ลาเต้", "กานดา")` จะได้ `คุณลาเต้ กานดาได้แล้วครับ`

### 3. `return`: ส่งผลลัพธ์กลับ

ไฟล์ [examples/10/area.py](../examples/10/area.py):

```python
def area(width, height):
    return width * height


room = area(4, 3)
hall = area(10, 6)
print(room, hall)
print(room + hall)
```

ผลลัพธ์:

```
12 60
72
```

`area(4, 3)` ทำงานเสร็จแล้วกลายเป็นค่า `12` เราจึงเก็บใส่ตัวแปร หรือเอาไปคำนวณต่อได้

### 4. `print()` กับ `return` ต่างกันอย่างไร

ไฟล์ [examples/10/print_or_return.py](../examples/10/print_or_return.py):

```python
def add_print(a, b):
    print(a + b)


def add_return(a, b):
    return a + b


x = add_print(2, 3)
y = add_return(2, 3)
print(x)
print(y)
```

ผลลัพธ์:

```
5
None
5
```

| | `print()` ในฟังก์ชัน | `return` |
|---|---|---|
| ทำอะไร | แสดงบนหน้าจอให้คนดู | ส่งค่ากลับให้โปรแกรมใช้ต่อ |
| เก็บใส่ตัวแปรแล้วได้ | `None` | ค่าจริง |

เลข 5 บรรทัดแรกมาจาก `print()` ข้างใน `add_print` ส่วน `x` ได้ `None` เพราะฟังก์ชันไม่ได้ส่งอะไรกลับ

### 5. `return` แล้วจบทันที

ไฟล์ [examples/10/ticket.py](../examples/10/ticket.py):

```python
def ticket(age):
    if age < 12:
        return 80
    if age >= 60:
        return 100
    return 160


for age in [8, 12, 60]:
    print(age, ticket(age))
```

ผลลัพธ์:

```
8 80
12 160
60 100
```

เมื่อเจอ `return` ฟังก์ชันจบทันที บรรทัดที่เหลือไม่ถูกทำ จึงไม่ต้องใช้ `elif` หรือ `else` และถ้าอยู่ในลูป `return` จะออกจากลูปด้วย

### 6. ค่าเริ่มต้น และการระบุชื่อ

ไฟล์ [examples/10/order.py](../examples/10/order.py):

```python
def order(menu, cups=1, sweet=50):
    print(f"{menu} {cups} แก้ว หวาน {sweet}%")


order("ลาเต้")
order("โกโก้", 2)
order("ชาเย็น", sweet=25)
```

ผลลัพธ์:

```
ลาเต้ 1 แก้ว หวาน 50%
โกโก้ 2 แก้ว หวาน 50%
ชาเย็น 1 แก้ว หวาน 25%
```

- `cups=1` คือ **ค่าเริ่มต้น** ใช้เมื่อตอนเรียกไม่ได้ส่งค่ามา
- `sweet=25` ตอนเรียก คือ **ระบุชื่อ** จึงข้าม `cups` ไปได้
- พารามิเตอร์ที่มีค่าเริ่มต้นต้องอยู่หลังตัวที่ไม่มี

### 7. ส่งกลับสองค่า

ไฟล์ [examples/10/low_high.py](../examples/10/low_high.py):

```python
def low_high(temps):
    return min(temps), max(temps)


low, high = low_high([31, 28, 34])
print(f"ต่ำสุด {low} สูงสุด {high}")
```

ผลลัพธ์:

```
ต่ำสุด 28 สูงสุด 34
```

คั่นด้วย comma หลัง `return` จะได้ทูเพิล แล้วแตกค่าใส่สองตัวแปรเหมือนในบทที่ 08

### 8. ขอบเขตตัวแปร

ไฟล์ [examples/10/scope.py](../examples/10/scope.py):

```python
price = 100


def sale():
    price = 80
    print("ข้างใน", price)


sale()
print("ข้างนอก", price)
```

ผลลัพธ์:

```
ข้างใน 80
ข้างนอก 100
```

ตัวแปรที่ตั้งค่าในฟังก์ชันเป็น **ตัวแปรภายใน (local)** เหมือนกระดาษทดในห้องครัว ใช้เสร็จก็ทิ้ง ไม่ยุ่งกับข้างนอกแม้ชื่อเหมือนกัน

- ข้างนอกมองไม่เห็นตัวแปรข้างใน
- ข้างในอ่านตัวแปรข้างนอกได้ แต่ถ้าตั้งค่า จะได้ตัวใหม่ที่อยู่ข้างใน
- ทางที่ปลอดภัย: **รับเข้าทางพารามิเตอร์ ส่งออกทาง `return`**

### 9. รวมทุกอย่าง: ตู้ส่งพัสดุ

ค่าส่งเริ่มที่ 30 บาท เกิน 2 กิโลกรัม คิดเพิ่มกิโลละ 10 บาท ส่งด่วนเพิ่ม 40 บาท

ไฟล์ [examples/10/parcel.py](../examples/10/parcel.py):

```python
def ask_number(text):
    while True:
        number = int(input(text))
        if number > 0:
            return number
        print("ต้องมากกว่า 0")


def shipping(weight, express=False):
    cost = 30
    if weight > 2:
        cost += (weight - 2) * 10
    if express:
        cost += 40
    return cost


kilos = ask_number("น้ำหนัก (กก.): ")
normal = shipping(kilos)
fast = shipping(kilos, express=True)
print(f"ส่งธรรมดา {normal} บาท")
print(f"ส่งด่วน {fast} บาท")
```

ตัวอย่างการรัน:

```
น้ำหนัก (กก.): 0
ต้องมากกว่า 0
น้ำหนัก (กก.): 5
ส่งธรรมดา 60 บาท
ส่งด่วน 100 บาท
```

- `ask_number` ถามซ้ำจนกว่าจะได้เลขที่ใช้ได้ แล้ว `return` ออกจากทั้งลูปและฟังก์ชัน
- `shipping` มีหน้าที่คิดเงินอย่างเดียว จึงเรียกซ้ำสองแบบได้
- ส่วนล่างอ่านเหมือนสรุปขั้นตอน: ถาม คิด แสดง

ถ้าพิมพ์ตัวหนังสือ เช่น `ห้า` จะยังได้ `ValueError` วิธีจัดการอยู่ในบทที่ 11

---

## ข้อผิดพลาดที่พบบ่อย

### 1. ลืมวงเล็บตอนเรียก

```python
def show_line():
    print("-" * 20)

show_line
```

**ผล:** ไม่มีอะไรแสดง และไม่มี error
**วิธีแก้:** `show_line()`

### 2. เรียกก่อนสร้าง

```python
show_line()

def show_line():
    print("-" * 20)
```

```
NameError: name 'show_line' is not defined
```

**วิธีแก้:** ย้าย `def` ขึ้นไปไว้ด้านบนของไฟล์

### 3. ส่งค่าไม่ครบ

```python
def call_queue(name, drink):
    print(f"คุณ{name} {drink}ได้แล้วครับ")

call_queue("กานดา")
```

```
TypeError: call_queue() missing 1 required positional argument: 'drink'
```

**วิธีแก้:** ดูชื่อท้ายข้อความ ที่นี่ขาด `drink` ให้ส่งให้ครบ

### 4. ใช้ `print()` แทน `return`

```python
def area(width, height):
    print(width * height)

total = area(4, 3) + 5
```

```
12
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

**สาเหตุ:** ฟังก์ชันส่ง `None` กลับมา จึงเอาไปบวกไม่ได้
**วิธีแก้:** `return width * height`

### 5. ใช้ตัวแปรภายในจากข้างนอก

```python
def area(width, height):
    result = width * height
    return result

area(4, 3)
print(result)
```

```
NameError: name 'result' is not defined
```

**วิธีแก้:** เก็บค่าที่ส่งกลับ `room = area(4, 3)` แล้ว `print(room)`

### 6. แก้ตัวแปรข้างนอกจากในฟังก์ชัน

```python
count = 0

def add_one():
    count += 1

add_one()
```

```
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

**สาเหตุ:** พอมีการตั้งค่า `count` ในฟังก์ชัน Python ถือว่าเป็นตัวแปรภายใน ซึ่งยังไม่มีค่าให้บวก
**วิธีแก้:** รับเข้าและส่งกลับ

```python
def add_one(count):
    return count + 1

count = add_one(0)
```

---

## ลองทำดู (แบบฝึกหัด)

โจทย์อยู่ในไฟล์ [exercises/10-functions.md](../exercises/10-functions.md)

- **ข้อ 1 (ง่าย):** ทายผลลัพธ์ 6 ชุด
- **ข้อ 2 (ปานกลาง):** ซ่อมโปรแกรมสนามแบดให้เช่าที่มีจุดผิด 4 จุด
- **ข้อ 3 (ท้าทาย):** โปรแกรมหารค่าทริป

ทำให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/10-functions.md)

---

## สรุป

- `def` คือสร้าง ส่วน `ชื่อ()` คือเรียก ต้องสร้างก่อนเรียก
- พารามิเตอร์รับข้อมูลเข้า ตั้งค่าเริ่มต้นได้
- `return` ส่งค่ากลับและจบฟังก์ชันทันที ไม่มี `return` จะได้ `None`
- `print()` ให้คนดู `return` ให้โปรแกรมใช้ต่อ
- ตัวแปรในฟังก์ชันแยกจากข้างนอก

บทต่อไป: **บทที่ 11 — อ่าน error และจัดการด้วย `try` / `except`**

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [การสร้างฟังก์ชัน](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [ค่าเริ่มต้นของพารามิเตอร์](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [การระบุชื่อตอนเรียก](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
