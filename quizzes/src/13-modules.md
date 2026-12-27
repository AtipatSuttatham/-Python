## ปรนัย
### เขียน `from math import floor` แล้ว ควรเรียกใช้อย่างไร
* `floor(7.9)`
- `math.floor(7.9)`
- `floor.math(7.9)`
- `import floor(7.9)`
! out("from math import floor\nprint(floor(7.9))") == "7"
! err("from math import floor\nmath.floor(7.9)") == "NameError"
> นำเข้าเฉพาะ `floor` จึงไม่รู้จักชื่อ `math`
### ขนม 25 ชิ้น ใส่กล่องละ 6 ชิ้น ต้องใช้กี่กล่องจึงใส่ได้หมด
```
import math
print(math.ceil(25 / 6))
```
* `5`
- `4`
- `4.17`
- `6`
> 25 ÷ 6 ได้ราว 4.17 ปัดขึ้นเป็น 5
### โปรแกรมนี้แสดงผลอะไร
```
from datetime import date, timedelta
print(date(2026, 4, 29) + timedelta(days=3))
```
* `2026-05-02`
- `2026-04-32`
- `2026-05-01`
- `2026-05-03`
> เมษายนมี 30 วัน โมดูลข้ามเดือนให้เอง
### อยากสุ่มหยิบชื่อหนึ่งชื่อจากลิสต์ `names` ข้อใดเหมาะที่สุด
* `random.choice(names)`
- `random.shuffle(names)`
- `random.randint(names)`
- `random.names()`
! out('import random\nprint(random.choice(["a"]), random.shuffle(["a"]))') == "a None"
! err('import random\nrandom.randint(["a"])') == "TypeError"
> `shuffle` สลับทั้งลิสต์แล้วส่ง `None` กลับ
## ถูกผิด
### `random.randint(1, 6)` มีโอกาสได้เลข 6
= ถูก
! {random.randint(1, 6) for _ in range(5000)} == {1, 2, 3, 4, 5, 6}
> `randint` รวมเลขตัวท้ายด้วย ต่างจาก `range`
### ตั้งชื่อไฟล์ของเราว่า `random.py` ได้โดยไม่มีผลอะไร
= ผิด
> Python อาจนำไฟล์ของเรามาใช้แทนโมดูลจริง แล้วเกิด error
### `date.today() + 7` คือวันที่ในอีก 7 วันข้างหน้า
= ผิด
! err("from datetime import date\ndate.today() + 7") == "TypeError"
> เกิด `TypeError` ต้องบวกด้วย `timedelta(days=7)`
## จับคู่
### จับคู่โค้ดกับผลลัพธ์ (นำเข้า `math` และ `date` แล้ว)
@ `math.sqrt(16)` => `4.0`
@ `math.floor(4.8)` => `4`
@ `(date(2026, 7, 8) - date(2026, 7, 1)).days` => `7`
+ `5`
! out("import math\nfrom datetime import date\nprint(math.sqrt(16), math.floor(4.8), (date(2026, 7, 8) - date(2026, 7, 1)).days)") == "4.0 4 7"
> `sqrt` ให้ทศนิยมเสมอ ส่วน `floor` ให้จำนวนเต็ม
