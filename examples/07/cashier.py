# บทที่ 07 — break และ continue: เครื่องคิดเงิน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

total = 0
while True:
    price = int(input("ราคา (0 เพื่อจบ): "))
    if price == 0:
        break
    if price < 0:
        print("ราคาไม่ถูกต้อง")
        continue
    total += price
print(f"รวม {total} บาท")
