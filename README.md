# Python พื้นฐาน (รหัสวิชา 204101)

สื่อการสอนภาษา Python ภาษาไทย สำหรับคนที่ **ไม่เคยเขียนโปรแกรมมาก่อน**

เมื่อเรียนจบ คุณจะสามารถ:

- เข้าใจว่าโปรแกรมคืออะไร และ Python ทำงานอย่างไร
- ติดตั้งและรัน Python บนเครื่องของตัวเองได้
- เขียนโปรแกรมสั้น ๆ ที่ใช้ตัวแปร เงื่อนไข ลูป ฟังก์ชัน และโครงสร้างข้อมูลพื้นฐานได้
- อ่านข้อความ error และแก้ปัญหาเบื้องต้นได้ด้วยตัวเอง
- สร้างโปรเจกต์เล็ก ๆ ได้สำเร็จอย่างน้อย 1 ชิ้น

## วิธีใช้สื่อนี้

1. ดู **วิดีโอที่ 1** (สอนเต็มบท) คู่กับ **สไลด์ PDF** ของบทนั้น
2. อ่าน **บทเรียนฉบับเต็ม** ในโฟลเดอร์ `lessons/` และพิมพ์โค้ดตัวอย่างตามด้วยตัวเอง (อย่าคัดลอกแล้ววาง — การพิมพ์เองช่วยให้จำได้ดีกว่า)
3. ทำแบบฝึกหัดในโฟลเดอร์ `exercises/` หรือใบแบบฝึกหัด PDF ใน `worksheets/` ให้ได้ก่อน แล้วค่อยเปิดดูเฉลยใน `solutions/`
4. ก่อนเริ่มบทใหม่ ทบทวนด้วย **วิดีโอที่ 2** (สรุป 5 นาที), **ไฟล์สรุป** และ **รูปสรุป** แล้วเช็กความเข้าใจด้วย **แบบทดสอบ 10 ข้อ** ใน `quizzes/`
5. ถ้าติดตรงไหน ให้กลับไปอ่านหัวข้อ "ข้อผิดพลาดที่พบบ่อย" ของบทนั้น

## สื่อในแต่ละบท

| สื่อ | ที่อยู่ |
|---|---|
| สไลด์ PDF | `slides/XX-ชื่อบท.pdf` |
| ใบแบบฝึกหัด PDF โจทย์ละเอียดพร้อมตัวอย่างการแสดงผลหลายแบบ | `worksheets/XX-ชื่อบท.pdf` |
| แบบทดสอบ PDF บทละ 10 ข้อ (ปรนัย ถูกผิด จับคู่) · เฉลย | `quizzes/XX-ชื่อบท.pdf` · `quizzes/answers/XX-ชื่อบท.pdf` |
| รูปสรุป (1080×1350) | `images/XX-ชื่อบท.png` |
| ไฟล์สรุป | `summaries/XX-ชื่อบท.md` |
| วิดีโอที่ 1 สอนเต็มบท / วิดีโอที่ 2 สรุป ≤ 5 นาที | YouTube (ลิงก์อยู่ในไฟล์สรุป) · ซับไตเติลและบทพูดอยู่ใน `videos/` |
| บทเรียนฉบับเต็ม · แบบฝึกหัด · เฉลย | `lessons/` · `exercises/` · `solutions/` |

## โครงสร้างโฟลเดอร์

| โฟลเดอร์ | เก็บอะไร |
|---|---|
| `lessons/` | บทเรียนฉบับเต็ม บทละ 1 ไฟล์ (`XX-ชื่อบท.md`) |
| `examples/` | โค้ดตัวอย่างที่รันได้จริง แยกโฟลเดอร์ตามเลขบท เช่น `examples/00/` |
| `exercises/` | แบบฝึกหัดท้ายบท |
| `worksheets/` | ใบแบบฝึกหัด PDF ขนาด A4 พิมพ์แล้วเขียนตอบได้ และต้นฉบับในโฟลเดอร์ `src/` |
| `quizzes/` | แบบทดสอบ PDF บทละ 10 ข้อ เฉลยอยู่ใน `answers/` และต้นฉบับอยู่ใน `src/` |
| `solutions/` | เฉลยแบบฝึกหัด คำอธิบายอยู่ในไฟล์ `.md` และโค้ดเฉลยแยกโฟลเดอร์ตามเลขบท |
| `projects/` | โปรเจกต์ท้ายคอร์ส (โปรแกรมเต็มของบทที่ 15) |
| `slides/` | สไลด์ PDF ของแต่ละบท และต้นฉบับ HTML ในโฟลเดอร์ชื่อบท |
| `images/` | รูปสรุปบทละ 1 รูป (1080×1350) ต้นฉบับ HTML อยู่ใน `images/src/` |
| `summaries/` | ไฟล์สรุปเนื้อหาแต่ละบท พร้อมลิงก์วิดีโอ |
| `videos/` | บทพูดและไฟล์ซับไตเติล (`.srt`) ของวิดีโอ ส่วนตัววิดีโออยู่บน YouTube |
| `assets/` | ธีมสไลด์และฟอนต์ (สัญญาอนุญาต OFL) ที่ใช้ทำสื่อ |
| `tools/` | สคริปต์ Python สำหรับสร้างสไลด์ รูป และวิดีโอ (สำหรับผู้จัดทำ) |
| `docs/` | คู่มือการจัดทำสื่อ เช่น แนวทางการเขียน นโยบายลิขสิทธิ์ และเช็กลิสต์ (สำหรับผู้จัดทำ) |

ผู้เรียนใช้แค่ 10 โฟลเดอร์แรกในตาราง ส่วน `assets/`, `tools/` และ `docs/` ใช้สำหรับผลิตสื่อ

## สารบัญ

| บท | หัวข้อ | สถานะ |
|---|---|---|
| 00 | [เริ่มต้นกับ Python](lessons/00-getting-started.md) · [สไลด์](slides/00-getting-started.pdf) · [ใบแบบฝึกหัด](worksheets/00-getting-started.pdf) · [แบบทดสอบ](quizzes/00-getting-started.pdf) · [สรุป](summaries/00-getting-started.md) | ✅ พร้อมใช้ (รออัปโหลดวิดีโอ) |
| 01 | [แสดงผลด้วย `print()` และ comment](lessons/01-print-and-comments.md) · [สไลด์](slides/01-print-and-comments.pdf) · [ใบแบบฝึกหัด](worksheets/01-print-and-comments.pdf) · [แบบทดสอบ](quizzes/01-print-and-comments.pdf) · [สรุป](summaries/01-print-and-comments.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 02 | [ตัวแปรและชนิดข้อมูล](lessons/02-variables-and-types.md) · [สไลด์](slides/02-variables-and-types.pdf) · [ใบแบบฝึกหัด](worksheets/02-variables-and-types.pdf) · [แบบทดสอบ](quizzes/02-variables-and-types.pdf) · [สรุป](summaries/02-variables-and-types.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 03 | [ตัวดำเนินการ](lessons/03-operators.md) · [สไลด์](slides/03-operators.pdf) · [ใบแบบฝึกหัด](worksheets/03-operators.pdf) · [แบบทดสอบ](quizzes/03-operators.pdf) · [สรุป](summaries/03-operators.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 04 | [รับข้อมูลด้วย `input()`](lessons/04-input.md) · [สไลด์](slides/04-input.pdf) · [ใบแบบฝึกหัด](worksheets/04-input.pdf) · [แบบทดสอบ](quizzes/04-input.pdf) · [สรุป](summaries/04-input.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 05 | [สตริง](lessons/05-strings.md) · [สไลด์](slides/05-strings.pdf) · [ใบแบบฝึกหัด](worksheets/05-strings.pdf) · [แบบทดสอบ](quizzes/05-strings.pdf) · [สรุป](summaries/05-strings.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 06 | [เงื่อนไข ตัดสินใจด้วย `if`](lessons/06-conditions.md) · [สไลด์](slides/06-conditions.pdf) · [ใบแบบฝึกหัด](worksheets/06-conditions.pdf) · [แบบทดสอบ](quizzes/06-conditions.pdf) · [สรุป](summaries/06-conditions.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 07 | [ลูป `for` และ `while`](lessons/07-loops.md) · [สไลด์](slides/07-loops.pdf) · [ใบแบบฝึกหัด](worksheets/07-loops.pdf) · [แบบทดสอบ](quizzes/07-loops.pdf) · [สรุป](summaries/07-loops.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 08 | [ลิสต์และทูเพิล](lessons/08-lists-tuples.md) · [สไลด์](slides/08-lists-tuples.pdf) · [ใบแบบฝึกหัด](worksheets/08-lists-tuples.pdf) · [แบบทดสอบ](quizzes/08-lists-tuples.pdf) · [สรุป](summaries/08-lists-tuples.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 09 | [ดิกชันนารีและเซ็ต](lessons/09-dicts-sets.md) · [สไลด์](slides/09-dicts-sets.pdf) · [ใบแบบฝึกหัด](worksheets/09-dicts-sets.pdf) · [แบบทดสอบ](quizzes/09-dicts-sets.pdf) · [สรุป](summaries/09-dicts-sets.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 10 | [ฟังก์ชัน](lessons/10-functions.md) · [สไลด์](slides/10-functions.pdf) · [ใบแบบฝึกหัด](worksheets/10-functions.pdf) · [แบบทดสอบ](quizzes/10-functions.pdf) · [สรุป](summaries/10-functions.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 11 | [อ่าน error และ `try` / `except`](lessons/11-errors.md) · [สไลด์](slides/11-errors.pdf) · [ใบแบบฝึกหัด](worksheets/11-errors.pdf) · [แบบทดสอบ](quizzes/11-errors.pdf) · [สรุป](summaries/11-errors.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 12 | [อ่าน/เขียนไฟล์](lessons/12-files.md) · [สไลด์](slides/12-files.pdf) · [ใบแบบฝึกหัด](worksheets/12-files.pdf) · [แบบทดสอบ](quizzes/12-files.pdf) · [สรุป](summaries/12-files.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 13 | [โมดูลมาตรฐาน](lessons/13-modules.md) · [สไลด์](slides/13-modules.pdf) · [ใบแบบฝึกหัด](worksheets/13-modules.pdf) · [แบบทดสอบ](quizzes/13-modules.pdf) · [สรุป](summaries/13-modules.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 14 | [แนะนำคลาสและออบเจกต์](lessons/14-classes.md) · [สไลด์](slides/14-classes.pdf) · [ใบแบบฝึกหัด](worksheets/14-classes.pdf) · [แบบทดสอบ](quizzes/14-classes.pdf) · [สรุป](summaries/14-classes.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |
| 15 | [โปรเจกต์ท้ายคอร์ส: สมุดรายรับรายจ่าย](lessons/15-final-project.md) · [สไลด์](slides/15-final-project.pdf) · [ใบแบบฝึกหัด](worksheets/15-final-project.pdf) · [แบบทดสอบ](quizzes/15-final-project.pdf) · [สรุป](summaries/15-final-project.md) | รอฟังตรวจเสียงพากย์ (รออัปโหลดวิดีโอ) |

## สิ่งที่ต้องมี

- คอมพิวเตอร์ Windows, macOS หรือ Linux
- Python 3.12 ขึ้นไป (วิธีติดตั้งอยู่ในบทที่ 00)
- ไม่ต้องมีพื้นฐานการเขียนโปรแกรมมาก่อน

## สัญญาอนุญาต

- **เนื้อหาบทเรียน** เผยแพร่ภายใต้ [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.th)
- **โค้ดตัวอย่างและเฉลย** เผยแพร่ภายใต้ [MIT License](LICENSE.md)

รายละเอียดอยู่ในไฟล์ [LICENSE.md](LICENSE.md) และสื่อภายนอกที่ใช้ (ถ้ามี) ระบุไว้ใน [CREDITS.md](CREDITS.md)

## ข้อความปฏิเสธความเกี่ยวข้อง

> สื่อการสอนนี้จัดทำขึ้นโดยอิสระ ไม่มีความเกี่ยวข้องกับ และไม่ได้รับการรับรองจาก Python Software Foundation
>
> "Python" เป็นเครื่องหมายการค้าจดทะเบียนของ Python Software Foundation

---
© 2026 นายอธิภัทร สุตธรรม
