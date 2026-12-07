# บทที่ 07 — สะสมยอดในลูป
# © 2026 นายอธิภัทร สุตธรรม — MIT License

total = 0
for day in range(1, 4):
    sales = int(input(f"ยอดขายวันที่ {day}: "))
    total += sales
print(f"รวม 3 วัน {total} บาท")
