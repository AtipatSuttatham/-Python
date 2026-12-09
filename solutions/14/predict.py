# เฉลยบทที่ 14 — ข้อ 1 ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

class Box:
    def __init__(self, size):
        self.size = size
        self.items = 0

    def put(self, n):
        self.items += n
        return self.size - self.items


a = Box(5)
b = Box(3)

print("ชุด 1")
print(a.size, b.size)

print("ชุด 2")
print(a.put(2))

print("ชุด 3")
a.put(1)
print(a.items, b.items)

print("ชุด 4")
print(b.put(4))

print("ชุด 5")
c = a
c.put(1)
print(a.items)

print("ชุด 6")
print(type(a))
