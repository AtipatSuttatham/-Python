# เฉลย บทที่ 10: ฟังก์ชัน

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย การติดแล้วหาทางออกเองคือวิธีเรียนเขียนโปรแกรมที่ได้ผลที่สุด

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

ไฟล์ [solutions/10/predict.py](10/predict.py)

| ชุด | ผล | เหตุผล |
|---|---|---|
| 1 | `8 ฮาฮา` | ฟังก์ชันเดียวใช้กับตัวเลขและข้อความได้ ข้อความคูณ 2 คือซ้ำสองครั้ง |
| 2 | `B` แล้ว `A` | `def` แค่สร้าง `A` แสดงตอนเรียก `hello()` ซึ่งอยู่หลัง `B` |
| 3 | `11 3 6` | ครั้งแรกใช้ค่าเริ่มต้น 10 ครั้งที่สามระบุชื่อจึงสลับลำดับได้ |
| 4 | `น้อย มาก` | 5 ไม่มากกว่า 5 จึงผ่านไปถึง `return` ตัวล่าง |
| 5 | `1` | `x` ในฟังก์ชันเป็นคนละตัวกับข้างนอก |
| 6 | `None` | คำนวณแล้วแต่ไม่ได้ `return` |

---

## ข้อ 2 (ปานกลาง): ซ่อมโปรแกรมสนามแบดให้เช่า

ไฟล์ [solutions/10/court.py](10/court.py):

```python
def rent(hours, member=False):
    cost = hours * 120
    if member:
        cost -= 50
    return cost


hours = int(input("กี่ชั่วโมง: "))
normal = rent(hours)
special = rent(hours, member=True)
print(f"ทั่วไป {normal} บาท")
print(f"สมาชิกประหยัด {normal - special} บาท")
```

**จุดผิดตามลำดับที่เจอ** (เลขบรรทัดนับตามโค้ดในโจทย์):

| รอบ | สิ่งที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|---|
| 1 | บรรทัด 2 `SyntaxError: expected ':'` | ลืม `:` ท้าย `def` | เติม `:` |
| 2 | บรรทัด 10 `TypeError: rent() missing 1 required positional argument: 'hours'` | ไม่ได้ส่งจำนวนชั่วโมง | `rent(hours, member=True)` |
| 3 | บรรทัด 11 `NameError: name 'cost' is not defined` | `cost` อยู่ในฟังก์ชัน ข้างนอกมองไม่เห็น | ใช้ `normal` |
| 4 | เห็น `ทั่วไป None บาท` แล้วบรรทัด 12 `TypeError` ที่มีคำว่า `NoneType` | ฟังก์ชัน `print` แทนที่จะส่งกลับ | บรรทัด 6 เป็น `return cost` |

**สังเกต:** จุดที่ 4 error ขึ้นที่บรรทัด 12 แต่ต้นเหตุอยู่บรรทัด 6 บรรทัดที่พังไม่ใช่บรรทัดที่ผิดเสมอไป

---

## ข้อ 3 (ท้าทาย): หารค่าทริป

ไฟล์ [solutions/10/trip_share.py](10/trip_share.py):

```python
def ask_number(text, low=1):
    while True:
        number = int(input(text))
        if number >= low:
            return number
        print(f"ต้องตั้งแต่ {low} ขึ้นไป")


def share(total, people):
    return total // people, total % people


total = ask_number("ค่าใช้จ่ายรวม: ")
people = ask_number("กี่คน: ", low=2)
each, left = share(total, people)
print(f"จ่ายคนละ {each} บาท")
if left > 0:
    print(f"ยังขาดอีก {left} บาท")
```

**แนวคิด:**

- **`ask_number` ใช้ซ้ำสองครั้ง** ครั้งแรกใช้ `low=1` ที่ตั้งไว้ ครั้งที่สองระบุ `low=2`
- **`return` ในลูป `while True`** ออกจากทั้งลูปและฟังก์ชัน จึงไม่ต้องใช้ `break`
- **`share` ส่งกลับสองค่า** `//` คือจ่ายคนละเท่าไร `%` คือเศษที่ยังไม่มีคนจ่าย
- `total` กับ `people` ใน `share` เป็นคนละตัวกับข้างนอก แค่บังเอิญชื่อเหมือนกัน

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
