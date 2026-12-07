# บทที่ 07 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

print("ชุด 1")
for i in range(3):
    print(i)

print("ชุด 2")
for i in range(2, 9, 3):
    print(i)

print("ชุด 3")
n = 10
while n > 3:
    n -= 4
print(n)

print("ชุด 4")
for letter in "ABC":
    if letter == "B":
        continue
    print(letter)

print("ชุด 5")
for i in range(5):
    if i == 2:
        break
    print(i)

print("ชุด 6")
total = 0
for i in range(1, 5):
    total += i
print(total)
