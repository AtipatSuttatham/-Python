# บทที่ 03 แบบฝึกหัดข้อ 3 — ตู้กดน้ำทอนเหรียญ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# ข้อมูล
price = 13          # ราคาน้ำ
inserted = 100      # เงินที่ลูกค้าใส่
stock = 4           # น้ำที่เหลือในตู้

# ขายได้เมื่อเงินพอ และยังมีน้ำ
can_sell = inserted >= price and stock > 0

# แตกเงินทอนเป็นเหรียญ 10, 5, 1
change = inserted - price
tens = change // 10
rest = change % 10          # เงินที่เหลือหลังทอนเหรียญสิบ
fives = rest // 5
ones = rest % 5

print("ราคา", price, "บาท ใส่เงิน", inserted, "บาท")
print("ขายได้ไหม", can_sell)
print("เงินทอน", change, "บาท")
print("เหรียญ 10 บาท", tens, "เหรียญ")
print("เหรียญ 5 บาท", fives, "เหรียญ")
print("เหรียญ 1 บาท", ones, "เหรียญ")
