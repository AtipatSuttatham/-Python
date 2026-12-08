# บทที่ 11 — except สองแบบ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

try:
    total = int(input("ค่าอาหาร: "))
    people = int(input("กี่คน: "))
    print(f"คนละ {total / people} บาท")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
except ZeroDivisionError:
    print("จำนวนคนเป็น 0 ไม่ได้")
