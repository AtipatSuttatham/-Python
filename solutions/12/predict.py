# บทที่ 12 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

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
