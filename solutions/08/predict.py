# บทที่ 08 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

print("ชุด 1")
a = [10, 20, 30, 40]
print(a[1], a[-1])

print("ชุด 2")
print(a[1:3])

print("ชุด 3")
b = [1, 2]
b.append(3)
b.insert(0, 9)
print(b)

print("ชุด 4")
c = ["x", "y", "z"]
c.pop(0)
print(c, len(c))

print("ชุด 5")
d = [3, 1, 2]
e = sorted(d)
print(d, e)

print("ชุด 6")
f = [5, 6]
g = f
g[0] = 0
print(f)
