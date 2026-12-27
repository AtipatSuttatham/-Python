# สรุปบทที่ 15: โปรเจกต์ท้ายคอร์ส สมุดรายรับรายจ่าย

> **Python พื้นฐาน (204101)** · สรุปย่อสำหรับทบทวน — อ่านฉบับเต็มได้ที่ [บทเรียน](../lessons/15-final-project.md)

![สรุปบทที่ 15](../images/15-final-project.png)

| สื่อของบทนี้ | ลิงก์ |
|---|---|
| สไลด์ (PDF) | [slides/15-final-project.pdf](../slides/15-final-project.pdf) |
| วิดีโอที่ 1 — สอนเต็มบท | (ใส่ลิงก์ YouTube) |
| วิดีโอที่ 2 — สรุปทบทวน 5 นาที | (ใส่ลิงก์ YouTube) |
| โปรแกรมเต็ม | [projects/money-book/money_book.py](../projects/money-book/money_book.py) |
| แบบฝึกหัด | [exercises/15-final-project.md](../exercises/15-final-project.md) |

---

## 1. ห้าขั้นของโปรเจกต์

| ขั้น | ชิ้นส่วน | หน้าที่ |
|---|---|---|
| 1 | `Entry` | เก็บหนึ่งรายการ |
| 2 | `get_totals` | รวมยอดรับและจ่าย |
| 3 | `save_entry` `load_entries` | บันทึกและอ่านไฟล์ |
| 4 | `ask_amount` | ถามจนกว่าจะได้ตัวเลข |
| 5 | เมนู | ต่อทุกชิ้นเข้าด้วยกัน |

ทำเสร็จหนึ่งขั้น รันทดสอบทันที

## 2. ข้อมูลอยู่สองที่

```python
entries.append(entry)    # ใช้ตอนนี้ หายเมื่อปิดโปรแกรม
save_entry(entry)        # ใช้ครั้งหน้า อยู่ในไฟล์
```

## 3. จุดผิดที่เจอบ่อย

| สาเหตุ | ผล | วิธีแก้ |
|---|---|---|
| `choice == 1` | ขึ้น `ไม่มีเมนูนี้` | `choice == "1"` |
| ลืม `float()` ตอนอ่านไฟล์ | `ValueError` ตอนดูสมุด | `float(amount)` |
| บรรทัดว่างใน `money.txt` | `ValueError` ... `not enough values` | ลบบรรทัดว่าง |
| comma ในชื่อรายการ | `ValueError` ... `too many values` | `.replace(",", "")` และลบ comma ที่เกินในไฟล์ |
| ลืม `save_entry` | เปิดใหม่แล้วรายการหาย | เรียก `save_entry(entry)` หลัง `append` |
| รันจากคนละโฟลเดอร์ | ขึ้น `เริ่มสมุดเล่มใหม่` | `cd` เข้าโฟลเดอร์ก่อน |

## ศึกษาเพิ่มเติม

เอกสารทางการของ Python (ภาษาอังกฤษ) เปิดอ่านหรือใช้ตรวจสอบรายละเอียดได้

- [บทแนะนำ Python ฉบับทางการ](https://docs.python.org/3/tutorial/index.html)
- [อ่านและเขียนไฟล์](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [เรียนอะไรต่อดี](https://docs.python.org/3/tutorial/whatnow.html)

---
© 2026 นายอธิภัทร สุตธรรม — เนื้อหา CC BY 4.0 / โค้ด MIT License
