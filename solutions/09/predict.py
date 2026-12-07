# บทที่ 09 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

print("ชุด 1")
a = {"x": 1, "y": 2}
print(a["y"])

print("ชุด 2")
a["x"] = 5
a["z"] = 9
print(len(a), a["x"])

print("ชุด 3")
print(a.get("q", 0), "y" in a, 2 in a)

print("ชุด 4")
b = {}
for letter in "noon":
    b[letter] = b.get(letter, 0) + 1
print(b)

print("ชุด 5")
print(len({3, 1, 3, 3}))

print("ชุด 6")
c = {1, 2, 3}
d = {2, 3, 4}
print(len(c & d), c - d)
