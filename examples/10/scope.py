# บทที่ 10 — ขอบเขตตัวแปร
# © 2026 นายอธิภัทร สุตธรรม — MIT License

price = 100


def sale():
    price = 80
    print("ข้างใน", price)


sale()
print("ข้างนอก", price)
