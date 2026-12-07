# บทที่ 05 — จัดรูปแบบตัวเลขใน f-string
# © 2026 นายอธิภัทร สุตธรรม — MIT License

total = 1234.5
share = total / 7
print(f"ยอดรวม {total:.2f} บาท")
print(f"ยอดรวม {total:,.2f} บาท")
print(f"คนละ {share:.2f} บาท")
print(f"คนดูคลิป {1500000:,} ครั้ง")
