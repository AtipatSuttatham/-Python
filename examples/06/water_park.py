# บทที่ 06 — รวมเงื่อนไขด้วย and or
# © 2026 นายอธิภัทร สุตธรรม — MIT License

age = int(input("อายุ: "))
is_student = input("เป็นนักเรียนไหม (y/n): ").strip().lower() == "y"

if age <= 3 or age >= 60:
    print("เข้าฟรี")
elif is_student and age <= 22:
    print("ค่าเข้า 60 บาท")
else:
    print("ค่าเข้า 100 บาท")
