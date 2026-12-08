# บทที่ 12 — เขียนไฟล์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

with open("note.txt", "w", encoding="utf-8") as file:
    file.write("ซื้อนม\n")
    file.write("รดน้ำต้นไม้\n")
print("บันทึกแล้ว")
