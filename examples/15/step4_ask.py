# บทที่ 15 — ขั้นที่ 4: ถามจำนวนเงินจนกว่าจะถูก
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def ask_amount():
    while True:
        try:
            amount = float(input("กี่บาท: "))
        except ValueError:
            print("พิมพ์ตัวเลขเท่านั้น")
        else:
            if amount > 0:
                return amount
            print("ต้องมากกว่า 0")


print(ask_amount())
