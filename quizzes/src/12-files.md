## ปรนัย
### ไฟล์ `log.txt` มีข้อมูลอยู่แล้ว อยากเพิ่มบรรทัดใหม่โดยไม่ให้ของเดิมหาย ควรใช้โหมดใด
* `"a"`
- `"w"`
- `"r"`
- ไม่ต้องใส่โหมด
! out('for mode in "wa":\n    with open("x.txt", mode) as f:\n        f.write(mode)\nprint(open("x.txt").read())') == "wa"
> `"a"` เขียนต่อท้าย ส่วน `"w"` ล้างของเดิม
### โปรแกรมนี้แสดงผลอะไร
```
with open("menu.txt", "w", encoding="utf-8") as file:
    file.write("ชา")
    file.write("นม")
with open("menu.txt", encoding="utf-8") as file:
    print(file.read())
```
* `ชานม`
- `ชา นม`
- `นม`
- `ชา`
> `write()` ไม่ขึ้นบรรทัดใหม่ให้ ต้องใส่ `\n` เอง
### โปรแกรมนี้แสดงผลอะไร
```
line = "คุกกี้,20\n"
name, price = line.strip().split(",")
print(price * 2)
```
* `2020`
- `40`
- `20 20`
- เกิด `TypeError`
> `price` เป็นข้อความ `"20"` ต้องใช้ `int()` ก่อนคำนวณ
### ข้อใดเขียนเลข 75 ลงไฟล์ได้ถูกต้อง
* `file.write("75\n")`
- `file.write(75)`
- `file.print("75")`
- `write(file, 75)`
! err('with open("x.txt", "w") as file:\n    file.write("75\\n")') == ""
! err('with open("x.txt", "w") as file:\n    file.write(75)') == "TypeError"
! err('with open("x.txt", "w") as file:\n    file.print("75")') == "AttributeError"
> `write()` รับเฉพาะข้อความ ส่งตัวเลขแล้วเกิด `TypeError`
## ถูกผิด
### เปิดไฟล์ที่ไม่มีอยู่ด้วยโหมด `"w"` จะเกิด `FileNotFoundError`
= ผิด
! err('open("new.txt", "w").close()') == ""
> โหมด `"w"` สร้างไฟล์ให้ error นี้เกิดตอนเปิดเพื่ออ่าน
### ใช้ `with` แล้วไม่ต้องสั่งปิดไฟล์เอง
= ถูก
! out('with open("x.txt", "w") as f:\n    f.write("a")\nprint(f.closed)') == "True"
> ไฟล์ถูกปิดเมื่อออกจากบล็อก `with`
### อ่านไฟล์ทีละบรรทัดด้วย `for` แต่ละบรรทัดไม่มี `\n` ติดมา
= ผิด
! out('with open("x.txt", "w") as f:\n    f.write("a\\nb\\n")\nfor line in open("x.txt"):\n    print(len(line))') == "2 2"
> มี `\n` ติดมา จึงใช้ `.strip()` ตัดออก
## จับคู่
### จับคู่อาการกับสาเหตุ
@ รันใหม่แล้วข้อมูลเก่าหายหมด => เปิดไฟล์ด้วยโหมด `"w"`
@ ทุกรายการติดกันเป็นบรรทัดเดียว => ลืมใส่ `\n` ตอนเขียน
@ เกิด `FileNotFoundError` ตอนอ่าน => ชื่อไฟล์หรือโฟลเดอร์ไม่ตรง
+ ลืมแปลงข้อมูลด้วย `int()`
> ลืม `int()` จะทำให้คำนวณผิดหรือเกิด `TypeError`
