# เฉลย บทที่ 12: อ่านและเขียนไฟล์ข้อความ

> ลองทำเองให้เต็มที่ก่อนเปิดเฉลย การติดแล้วหาทางออกเองคือวิธีเรียนเขียนโปรแกรมที่ได้ผลที่สุด

---

## ข้อ 1 (ง่าย): ทายผลลัพธ์ 6 ชุด

ไฟล์ [solutions/12/predict.py](12/predict.py)

| ชุด | ผล | เหตุผล |
|---|---|---|
| 1 | `AB` | ไม่มี `\n` จึงติดกัน |
| 2 | `C` | `"w"` ล้าง `AB` ออกก่อน |
| 3 | `CD` | `"a"` เก็บ `C` ไว้ แล้วเขียน `D` ต่อท้าย |
| 4 | `3` | สองบรรทัด 1 + 2 และ `int()` ยอมให้มี `\n` ท้ายข้อความได้ |
| 5 | `4545` | ค่าที่ได้จาก `split()` เป็นข้อความ คูณ 2 คือซ้ำสองครั้ง |
| 6 | `Y` | ไม่มีไฟล์ จึงพังที่ `open()` และข้าม `X` |

---

## ข้อ 2 (ปานกลาง): ซ่อมสมุดดื่มน้ำ

ไฟล์ [solutions/12/water.py](12/water.py):

```python
cups = int(input("วันนี้ดื่มกี่แก้ว: "))
with open("water.txt", "a", encoding="utf-8") as file:
    file.write(f"{cups}\n")

total = 0
with open("water.txt", encoding="utf-8") as file:
    for line in file:
        total += int(line)
print(f"รวม {total} แก้ว")
```

**จุดผิดตามลำดับที่เจอ** (เลขบรรทัดนับตามโค้ดในโจทย์):

| รอบ | สิ่งที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|---|
| 1 | บรรทัด 3 `SyntaxError: expected ':'` | ลืม `:` ท้าย `with` | เติม `:` |
| 2 | บรรทัด 4 `TypeError: write() argument must be str, not int` | เขียนตัวเลขตรง ๆ ไม่ได้ | `file.write(f"{cups}\n")` |
| 3 | บรรทัด 9 `TypeError` ที่มีคำว่า `'int' and 'str'` | ค่าจากไฟล์เป็นข้อความ | `total += int(line)` |
| 4 | รันครั้งที่สองได้ 5 ไม่ใช่ 8 | `"w"` ล้างของวันก่อน | `"a"` |

**สังเกต:** จุดที่ 4 ไม่มี error และรันครั้งแรกก็ถูก โปรแกรมที่ใช้ไฟล์จึงต้องทดสอบอย่างน้อยสองครั้ง

---

## ข้อ 3 (ท้าทาย): สมุดคำศัพท์

ไฟล์ [solutions/12/words.py](12/words.py):

```python
def load_words():
    words = {}
    try:
        with open("words.txt", encoding="utf-8") as file:
            for line in file:
                word, meaning = line.strip().split(",")
                words[word] = meaning
    except FileNotFoundError:
        print("เริ่มสมุดใหม่")
    return words


def save_word(word, meaning):
    with open("words.txt", "a", encoding="utf-8") as file:
        file.write(f"{word},{meaning}\n")


words = load_words()
while True:
    word = input("คำศัพท์: ")
    if word == "จบ":
        break
    if word in words:
        print(words[word])
    else:
        meaning = input("ยังไม่มี แปลว่า: ")
        words[word] = meaning
        save_word(word, meaning)
print(f"มี {len(words)} คำ")
```

**แนวคิด:**

- **อ่านครั้งเดียวตอนเริ่ม** เก็บไว้ในดิกชันนารี จากนั้นค้นในดิกชันนารี ไม่ต้องเปิดไฟล์ทุกครั้ง
- **คำใหม่ต้องเก็บสองที่** ในดิกชันนารีเพื่อใช้ตอนนี้ และในไฟล์เพื่อใช้ครั้งหน้า
- **`return words` อยู่นอก `try`** จึงได้ดิกชันนารีเสมอ ไม่ว่าจะมีไฟล์หรือไม่
- ถ้าคำแปลมี comma โปรแกรมจะพังตอนเปิดครั้งหน้า ลองตรวจด้วย `if "," in meaning:` ก่อนบันทึก

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
