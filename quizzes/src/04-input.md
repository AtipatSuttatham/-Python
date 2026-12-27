## ปรนัย
### ผู้ใช้พิมพ์ `4` โปรแกรมนี้แสดงผลอะไร
```
n = input()
print(n * 3)
```
* `444`
- `12`
- `4 4 4`
- เกิด `TypeError`
! out("n = input()\nprint(n * 3)", "4").split()[-1] == "444"
> `input()` ให้ `str` ข้อความคูณ 3 คือข้อความเดิมซ้ำสามครั้ง
### อยากถามน้ำหนักที่มีทศนิยม เช่น `2.5` ควรเขียนอย่างไร
* `weight = float(input("กี่กิโลกรัม: "))`
- `weight = int(input("กี่กิโลกรัม: "))`
- `weight = str(input("กี่กิโลกรัม: "))`
- `weight = input(float("กี่กิโลกรัม: "))`
! err('int(input("n"))', "2.5") == "ValueError" and err('float(input("n"))', "2.5") == ""
> `int("2.5")` เกิด `ValueError` และ `str` นำไปคำนวณไม่ได้
### โปรแกรมนี้แสดงผลอะไร
```
print(int(9.8) + int("2"))
```
* `11`
- `12`
- `11.8`
- เกิด `ValueError`
> `int(9.8)` ตัดทศนิยมทิ้งได้ 9 แล้วบวก 2
### ข้อใดทำให้ `is_vip` เป็น `True` เฉพาะเมื่อผู้ใช้พิมพ์ `y`
* `is_vip = input("VIP ไหม: ") == "y"`
- `is_vip = bool(input("VIP ไหม: "))`
- `is_vip = input("VIP ไหม: ") = "y"`
- `is_vip = input("VIP ไหม: ")`
! out('print(input("") == "y")', "n").endswith("False")
! out('print(bool(input("")))', "n").endswith("True")
> `bool()` ของข้อความที่ไม่ว่างได้ `True` ทุกครั้ง แม้พิมพ์ `n`
## ถูกผิด
### ถ้าผู้ใช้พิมพ์ตัวเลข `input()` จะส่งค่าเป็น `int` ให้เอง
= ผิด
! out("print(type(input()))", "7").endswith("<class 'str'>")
> ได้ `str` เสมอ ต้องแปลงด้วย `int()` หรือ `float()`
### `int("1,500")` เกิด `ValueError`
= ถูก
! err('int("1,500")') == "ValueError"
> comma ทำให้แปลงไม่ได้
### โปรแกรมหยุดรอที่ `input()` จนกว่าผู้ใช้จะกด Enter
= ถูก
> บรรทัดถัดไปทำงานหลังจากกด Enter แล้ว
## จับคู่
### ผู้ใช้พิมพ์ `6` เก็บไว้ใน `a` ด้วย `a = input()` จับคู่โค้ดกับผล
@ `print(a + a)` => `66`
@ `print(int(a) + 6)` => `12`
@ `print(float(a))` => `6.0`
+ เกิด `TypeError`
! out('a = "6"\nprint(a + a)\nprint(int(a) + 6)\nprint(float(a))') == "66 12 6.0"
> `a` เป็นข้อความ `"6"` จนกว่าจะแปลง
