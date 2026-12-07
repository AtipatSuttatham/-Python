# บทที่ 06 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

score = 70
menu = "Latte"

if score >= 70:
    print("A")
else:
    print("B")

if score > 70:
    print("C")
elif score > 50:
    print("D")
elif score > 60:
    print("E")

if score > 50:
    print("F")
if score > 60:
    print("G")

if menu == "latte":
    print("H")
else:
    print("I")

if score < 50 and menu == "Latte":
    print("J")
print("K")
