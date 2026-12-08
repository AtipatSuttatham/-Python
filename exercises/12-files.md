# แบบฝึกหัด บทที่ 12: อ่านและเขียนไฟล์ข้อความ

ทำทุกข้อให้ได้ก่อน แล้วค่อยเปิดดู [เฉลย](../solutions/12-files.md)

> สร้างโฟลเดอร์ใหม่สำหรับบทนี้ แล้วเก็บทุกไฟล์ไว้ในนั้น จะได้ไม่เผลอเขียนทับไฟล์อื่น

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

อ่านโค้ดข้างล่าง แล้ว **เขียนผลลัพธ์ของแต่ละชุดลงในกระดาษก่อน** ห้ามรันก่อนทาย ชุด 1 ถึง 4 ใช้ไฟล์เดียวกันต่อเนื่องกัน

```python
print("ชุด 1")
with open("test.txt", "w", encoding="utf-8") as file:
    file.write("A")
    file.write("B")
with open("test.txt", encoding="utf-8") as file:
    print(file.read())

print("ชุด 2")
with open("test.txt", "w", encoding="utf-8") as file:
    file.write("C")
with open("test.txt", encoding="utf-8") as file:
    print(file.read())

print("ชุด 3")
with open("test.txt", "a", encoding="utf-8") as file:
    file.write("D")
with open("test.txt", encoding="utf-8") as file:
    print(file.read())

print("ชุด 4")
with open("test.txt", "w", encoding="utf-8") as file:
    file.write("1\n2\n")
total = 0
with open("test.txt", encoding="utf-8") as file:
    for line in file:
        total += int(line)
print(total)

print("ชุด 5")
name, price = "ชาเย็น,45".split(",")
print(price * 2)

print("ชุด 6")
try:
    with open("no_file.txt", encoding="utf-8") as file:
        print("X")
except FileNotFoundError:
    print("Y")
```

จากนั้นพิมพ์โค้ดลงไฟล์ `predict.py` แล้วรัน เทียบกับคำตอบของคุณ

**คำใบ้:** ดูโหมดทุกครั้งที่เปิดไฟล์ และดูว่ามี `\n` ไหม

---

## ข้อ 2 (ปานกลาง): ซ่อมสมุดดื่มน้ำ

โปรแกรมบันทึกจำนวนแก้วน้ำที่ดื่มแต่ละวัน แล้วแสดงยอดรวมทุกวัน มี **จุดผิด 4 จุด** และมีจุดหนึ่งที่ไม่แสดง error

```python
# สมุดดื่มน้ำ
cups = int(input("วันนี้ดื่มกี่แก้ว: "))
with open("water.txt", "w", encoding="utf-8") as file
    file.write(cups)

total = 0
with open("water.txt", encoding="utf-8") as file:
    for line in file:
        total += line
print(f"รวม {total} แก้ว")
```

แก้เสร็จแล้ว **ลบไฟล์ `water.txt` ทิ้งก่อน** แล้วรันสองครั้ง ต้องได้แบบนี้:

```
วันนี้ดื่มกี่แก้ว: 3
รวม 3 แก้ว
```

```
วันนี้ดื่มกี่แก้ว: 5
รวม 8 แก้ว
```

**วิธีทำ:** พิมพ์โค้ดลงไฟล์ `drink.py` แล้วรัน แก้ทีละจุด

**คำใบ้:** ถ้าครั้งที่สองได้ 5 ให้ดูโหมด ถ้าได้ 35 ให้ดูว่าขึ้นบรรทัดใหม่หรือยัง

---

## ข้อ 3 (ท้าทาย): สมุดคำศัพท์

เขียนโปรแกรมสมุดคำศัพท์ที่จำคำได้แม้ปิดโปรแกรม เก็บใน `words.txt` บรรทัดละคำ เช่น `cat,แมว`

- `load_words()` อ่านไฟล์แล้วส่งกลับเป็นดิกชันนารี ถ้ายังไม่มีไฟล์ ให้แสดง `เริ่มสมุดใหม่` แล้วส่งดิกชันนารีว่าง
- `save_word(word, meaning)` เขียนคำใหม่ต่อท้ายไฟล์
- ถามคำศัพท์ไปเรื่อย ๆ ถ้ามีแล้วให้แสดงคำแปล ถ้ายังไม่มีให้ถามคำแปลแล้วบันทึก
- พิมพ์ `จบ` เพื่อออก แล้วแสดงจำนวนคำทั้งหมด

รันครั้งแรก:

```
เริ่มสมุดใหม่
คำศัพท์: cat
ยังไม่มี แปลว่า: แมว
คำศัพท์: จบ
มี 1 คำ
```

รันครั้งที่สอง:

```
คำศัพท์: cat
แมว
คำศัพท์: dog
ยังไม่มี แปลว่า: หมา
คำศัพท์: จบ
มี 2 คำ
```

**คำใบ้:** เริ่มจาก `words = {}` แล้วเติมทีละบรรทัดด้วย `words[word] = meaning`

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
