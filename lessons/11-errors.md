# บทที่ 11: อ่าน error และจัดการด้วย `try` / `except`

## เป้าหมายของบทนี้

หลังจบบทนี้ คุณจะ:

- อ่านข้อความ error แล้วบอกได้ว่าเกิดอะไร ที่บรรทัดไหน
- ใช้ `print()` หาจุดที่โปรแกรมคิดผิด แม้ไม่มี error
- ใช้ `try` / `except` ให้โปรแกรมทำงานต่อได้เมื่อผู้ใช้พิมพ์ผิด
- ดัก error เฉพาะชนิดที่คาดไว้ ไม่ซ่อนจุดผิดของตัวเอง

## ต้องรู้อะไรก่อน

- บทที่ 04: `input()` และ `int()`
- บทที่ 07: ลูป `while True`
- บทที่ 10: ฟังก์ชันและ `return`

---

## เนื้อหา

### 1. อ่านข้อความ error จากล่างขึ้นบน

Error ไม่ใช่คำตำหนิ แต่เหมือนใบแจ้งซ่อม บอกว่าอะไรเสียและเสียตรงไหน

ไฟล์ [examples/11/split_bill.py](../examples/11/split_bill.py) (ตั้งใจให้พัง):

```python
def per_person(total, people):
    return total / people


print("หารค่าอาหาร")
print(per_person(900, 0))
```

ผลลัพธ์ (ตัดเส้น `~~^~~` ที่ชี้ตำแหน่งออก เพื่อให้อ่านง่าย):

```
หารค่าอาหาร
Traceback (most recent call last):
  File "split_bill.py", line 6, in <module>
    print(per_person(900, 0))
  File "split_bill.py", line 2, in per_person
    return total / people
ZeroDivisionError: division by zero
```

เลขบรรทัดนับตามโค้ดข้างบน ถ้ารันไฟล์ใน `examples` จะเป็น 9 กับ 5 เพราะมีหัวไฟล์อยู่ 3 บรรทัด

| ลำดับ | ดูตรงไหน | รู้อะไร |
|---|---|---|
| 1 | บรรทัดล่างสุด | **เกิดอะไร** หารด้วยศูนย์ |
| 2 | `line` ตัวล่าง | **พังที่ไหน** บรรทัด 2 ใน `per_person` |
| 3 | `line` ตัวบน | **ใครเรียกมา** บรรทัด 6 ที่ส่งเลข 0 เข้าไป |

`<module>` คือส่วนหลักของไฟล์ที่อยู่นอกฟังก์ชัน

โค้ดพังที่บรรทัด 2 แต่ต้นเหตุคือเลข 0 ที่บรรทัด 6 **บรรทัดที่พังไม่ใช่บรรทัดที่ผิดเสมอไป**

### 2. ความผิดพลาดมีสามแบบ

| แบบ | อาการ | ตัวอย่าง | วิธีรับมือ |
|---|---|---|---|
| เขียนผิดรูปแบบ | ไม่เริ่มทำงานเลย `SyntaxError` | ลืม `:` | แก้โค้ด |
| พังระหว่างทำงาน | ทำไปได้บางส่วนแล้วหยุด | `int("ห้า")` | แก้โค้ด หรือใช้ `try` |
| คิดผิด | ไม่มี error แต่ผลลัพธ์ผิด | บวกผิดตัว | ใช้ `print()` ตรวจค่า |

### 3. ชื่อ error ที่เจอบ่อย

| ชื่อ | ความหมาย | ตรวจอะไรก่อน |
|---|---|---|
| `NameError` | ไม่รู้จักชื่อนี้ | สะกดผิด หรือยังไม่ได้สร้าง |
| `TypeError` | ชนิดข้อมูลใช้ด้วยกันไม่ได้ หรือส่งค่าไม่ครบ | ลืม `int()` หรือลืม `return` |
| `ValueError` | ชนิดถูก แต่ค่าใช้ไม่ได้ | ข้อความที่ส่งให้ `int()` |
| `IndexError` | ลิสต์ไม่มีตำแหน่งนี้ | ตำแหน่งเริ่มที่ 0 |
| `KeyError` | ดิกชันนารีไม่มี key นี้ | สะกด key |
| `ZeroDivisionError` | หารด้วยศูนย์ | ตัวหาร |

### 4. ไม่มี error แต่คำตอบผิด: ใช้ `print()` ตรวจค่า

อยากรวมราคา 40, 55 และ 30 ต้องได้ 125

ไฟล์ [examples/11/find_bug.py](../examples/11/find_bug.py) (ตั้งใจให้คิดผิด):

```python
def total_price(prices):
    total = 0
    for price in prices:
        total = price
        print("ตรวจ", price, total)
    return total


print(total_price([40, 55, 30]))
```

ผลลัพธ์:

```
ตรวจ 40 40
ตรวจ 55 55
ตรวจ 30 30
30
```

รอบที่สอง `total` ควรเป็น 95 แต่เห็น 55 แปลว่าค่าเดิมหายไป เพราะ `total = price` เขียนทับ ไม่ได้บวกเพิ่ม

แก้เป็น `total += price` จะได้ 125 แล้วลบบรรทัด `print("ตรวจ", ...)` ออกเมื่อแก้เสร็จ

### 5. `try` / `except`

ตอนเราเขียนโค้ดผิด เราแก้โค้ด แต่ตอน **ผู้ใช้** พิมพ์ผิด เราแก้ให้ล่วงหน้าไม่ได้ จึงต้องเตรียมแผนสำรอง เหมือนพกร่มไว้ ฝนไม่ตกก็ไม่ได้ใช้

ไฟล์ [examples/11/next_age.py](../examples/11/next_age.py):

```python
try:
    age = int(input("อายุ: "))
    print(f"ปีหน้าอายุ {age + 1}")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
print("จบโปรแกรม")
```

พิมพ์ `20`:

```
อายุ: 20
ปีหน้าอายุ 21
จบโปรแกรม
```

พิมพ์ `ยี่สิบ`:

```
อายุ: ยี่สิบ
พิมพ์ตัวเลขเท่านั้น
จบโปรแกรม
```

- `try:` คือลองทำ
- `except ValueError:` คือถ้าเกิด `ValueError` ให้ทำตรงนี้แทน
- พังที่บรรทัดไหน บรรทัดที่เหลือใน `try` **ถูกข้ามทั้งหมด**
- ไม่ว่าแบบไหน โปรแกรมก็ไปต่อที่บรรทัดหลัง `except`

### 6. `except` หลายแบบ

ไฟล์ [examples/11/two_errors.py](../examples/11/two_errors.py):

```python
try:
    total = int(input("ค่าอาหาร: "))
    people = int(input("กี่คน: "))
    print(f"คนละ {total / people} บาท")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
except ZeroDivisionError:
    print("จำนวนคนเป็น 0 ไม่ได้")
```

| ค่าอาหาร | กี่คน | ผลลัพธ์ |
|---|---|---|
| `900` | `3` | `คนละ 300.0 บาท` |
| `900` | `สาม` | `พิมพ์ตัวเลขเท่านั้น` |
| `900` | `0` | `จำนวนคนเป็น 0 ไม่ได้` |

Python ไล่ดูจากบนลงล่าง แล้วทำเฉพาะ `except` ที่ชนิดตรงกัน เพียงอันเดียว

### 7. `else` และการถามจนกว่าจะถูก

ไฟล์ [examples/11/ask_again.py](../examples/11/ask_again.py):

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

ตัวอย่างการรัน:

```
กี่แก้ว: สอง
พิมพ์ตัวเลขเท่านั้น
กี่แก้ว: 2
รับ 2 แก้ว
```

| ส่วน | ทำเมื่อไร |
|---|---|
| `try` | ลองทำเสมอ |
| `except` | เมื่อเกิด error ชนิดที่ระบุ |
| `else` | เมื่อ `try` ผ่านโดยไม่มี error |

มี `else` แล้ว ใน `try` จึงเหลือแค่บรรทัดที่อาจพัง ทำให้รู้ชัดว่าเราดัก error ของบรรทัดไหน

### 8. ดูข้อความของ error ด้วย `as`

ไฟล์ [examples/11/show_error.py](../examples/11/show_error.py):

```python
try:
    number = int("ห้า")
except ValueError as error:
    print("เกิดปัญหา:", error)
```

ผลลัพธ์:

```
เกิดปัญหา: invalid literal for int() with base 10: 'ห้า'
```

`as error` เก็บ error ไว้ในตัวแปรชื่อ `error` เหมาะกับตอนที่เราหาสาเหตุเอง ส่วนผู้ใช้ทั่วไปควรได้ข้อความที่อ่านเข้าใจ

### 9. อย่าใช้ `except:` เปล่า ๆ

ไฟล์ [examples/11/hidden_bug.py](../examples/11/hidden_bug.py) (ตัวอย่างที่ไม่ควรทำตาม):

```python
try:
    price = int("50")
    print(prise * 2)
except:
    print("พิมพ์ตัวเลขเท่านั้น")
```

ผลลัพธ์:

```
พิมพ์ตัวเลขเท่านั้น
```

ตัวเลขถูกอยู่แล้ว ที่ผิดคือสะกด `price` เป็น `prise` แต่ `except:` เปล่า ๆ รับ error **ทุกชนิด** จึงซ่อน `NameError` ไว้ และบอกสาเหตุผิด

เมื่อเปลี่ยนเป็น `except ValueError:` จะเห็น `NameError` ทันที และแก้ได้ตรงจุด

**เลือกใช้อะไรดี**

| สถานการณ์ | ใช้ |
|---|---|
| ตรวจก่อนได้ง่าย เช่น จำนวนต้องมากกว่า 0 | `if` |
| ต้องลองก่อนถึงรู้ เช่น แปลงข้อความเป็นตัวเลข | `try` |
| เราเขียนโค้ดผิดเอง | แก้โค้ด ไม่ใช่ครอบด้วย `try` |

### 10. รวมทุกอย่าง: ตู้ส่งพัสดุที่ไม่หยุดกลางทาง

ตู้ส่งพัสดุจากบทที่ 10 ยังหยุดเมื่อพิมพ์ตัวหนังสือ เราแก้แค่ฟังก์ชัน `ask_number` ส่วนอื่นเหมือนเดิมทั้งหมด

ไฟล์ [examples/11/parcel.py](../examples/11/parcel.py):

```python
def ask_number(text):
    while True:
        try:
            number = int(input(text))
        except ValueError:
            print("พิมพ์ตัวเลขเท่านั้น")
        else:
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
น้ำหนัก (กก.): ห้า
พิมพ์ตัวเลขเท่านั้น
น้ำหนัก (กก.): 0
ต้องมากกว่า 0
น้ำหนัก (กก.): 5
ส่งธรรมดา 60 บาท
ส่งด่วน 100 บาท
```

`try` ดูว่าเป็นตัวเลขไหม `if` ดูว่าตัวเลขใช้ได้ไหม ผ่านทั้งสองด่านจึง `return`

`int()` รับเฉพาะจำนวนเต็ม พิมพ์ `3.5` จึงได้คำว่า `พิมพ์ตัวเลขเท่านั้น` เช่นกัน ถ้าต้องการทศนิยมให้ใช้ `float()`

---

## ข้อผิดพลาดที่พบบ่อย

### 1. มี `try` แต่ไม่มี `except`

```python
try:
    cups = int("2")
print(cups)
```

```
SyntaxError: expected 'except' or 'finally' block
```

**วิธีแก้:** เติม `except ValueError:` ต่อจาก `try` (`finally` เป็นอีกส่วนหนึ่งที่บทนี้ยังไม่ใช้)

### 2. ดักผิดชนิด

```python
try:
    cups = int("สอง")
except TypeError:
    print("พิมพ์ตัวเลขเท่านั้น")
```

```
ValueError: invalid literal for int() with base 10: 'สอง'
```

**วิธีแก้:** ใช้ชื่อเดียวกับที่เห็นในบรรทัดสุดท้ายของ error คือ `except ValueError:`

### 3. บรรทัดที่พังอยู่นอก `try`

```python
cups = "สอง"
try:
    print("รับออร์เดอร์")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
print(int(cups) * 50)
```

```
รับออร์เดอร์
ValueError: invalid literal for int() with base 10: 'สอง'
```

**วิธีแก้:** ย้ายบรรทัดที่มี `int()` เข้าไปใน `try`

### 4. ใช้ตัวแปรที่ไม่ได้ค่า

```python
try:
    cups = int("สอง")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
print(cups * 50)
```

```
พิมพ์ตัวเลขเท่านั้น
NameError: name 'cups' is not defined
```

**สาเหตุ:** `int()` พังก่อน `cups` จึงไม่ถูกสร้าง
**วิธีแก้:** ย้ายบรรทัดที่ใช้ `cups` ไปไว้ใน `else` หรือถามซ้ำด้วย `while True`

### 5. สะกดชื่อ error ผิด

```python
try:
    cups = int("สอง")
except Valueerror:
    print("พิมพ์ตัวเลขเท่านั้น")
```

```
NameError: name 'Valueerror' is not defined. Did you mean: 'ValueError'?
```

**สังเกต:** จะเห็น error สองชุด ชุดบนคือ `ValueError` ตัวเดิม ชุดล่างคือชื่อที่สะกดผิด และจะไม่รู้เลยจนกว่าจะมีคนพิมพ์ผิดจริง
**วิธีแก้:** `ValueError` มีตัวใหญ่สองตัว คือ V กับ E

### 6. ใช้ `except:` เปล่า ๆ

**ผล:** จุดผิดของเราถูกซ่อน ดูตัวอย่างในหัวข้อ 9
**วิธีแก้:** ระบุชนิดเสมอ เช่น `except ValueError:`

---

## ลองทำดู (แบบฝึกหัด)

โจทย์อยู่ในไฟล์ [exercises/11-errors.md](../exercises/11-errors.md)

- **ข้อ 1 (ง่าย):** ทายผลลัพธ์ 6 ชุด
- **ข้อ 2 (ปานกลาง):** ซ่อมโปรแกรมตู้ขนมที่มีจุดผิด 4 จุด
- **ข้อ 3 (ท้าทาย):** สมุดนับก้าวที่พิมพ์ผิดแล้วไม่พัง

ทำให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/11-errors.md)

---

## สรุป

- อ่าน error จากล่างขึ้นบน: เกิดอะไร พังที่ไหน ใครเรียกมา
- ไม่มี error แต่ผลลัพธ์ผิด ให้ใช้ `print()` ตรวจค่าทีละรอบ
- `try` ลองทำ `except` แผนสำรอง `else` ทำเมื่อผ่าน
- พังที่บรรทัดไหน บรรทัดที่เหลือใน `try` ถูกข้าม
- ระบุชนิด error เสมอ อย่าใช้ `except:` เปล่า ๆ

บทต่อไป: **บทที่ 12 — อ่านและเขียนไฟล์ข้อความ**

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [ข้อผิดพลาดและการอ่านข้อความ error](https://docs.python.org/3/tutorial/errors.html#exceptions)
- [การจัดการด้วย try และ except](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)
- [รายชื่อ error ใน Python](https://docs.python.org/3/builtins/exceptions.html#concrete-exceptions)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
