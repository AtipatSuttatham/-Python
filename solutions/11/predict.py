# บทที่ 11 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

print("ชุด 1")
try:
    print("A")
    n = int("5")
    print("B")
except ValueError:
    print("C")

print("ชุด 2")
try:
    print("A")
    n = int("ห้า")
    print("B")
except ValueError:
    print("C")

print("ชุด 3")
try:
    print(10 / 0)
except ValueError:
    print("V")
except ZeroDivisionError:
    print("Z")

print("ชุด 4")
try:
    n = int("3")
except ValueError:
    print("E")
else:
    print(n * 2)

print("ชุด 5")
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return 0
print(to_number("7") + to_number("เจ็ด"))

print("ชุด 6")
total = 0
for text in ["1", "x", "3"]:
    try:
        total += int(text)
    except ValueError:
        print("ข้าม", text)
print(total)
