# บทที่ 10 — เฉลยข้อ 1: ทายผลลัพธ์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

print("ชุด 1")
def double(n):
    return n * 2
print(double(4), double("ฮา"))

print("ชุด 2")
def hello():
    print("A")
print("B")
hello()

print("ชุด 3")
def add(a, b=10):
    return a + b
print(add(1), add(1, 2), add(b=1, a=5))

print("ชุด 4")
def size(n):
    if n > 5:
        return "มาก"
    return "น้อย"
print(size(5), size(6))

print("ชุด 5")
x = 1
def change():
    x = 9
change()
print(x)

print("ชุด 6")
def plus_one(n):
    n + 1
print(plus_one(3))
