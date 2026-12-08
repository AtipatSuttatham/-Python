# บทที่ 12 — อ่านทั้งไฟล์ (รัน write_note.py ก่อน)
# © 2026 นายอธิภัทร สุตธรรม — MIT License

with open("note.txt", encoding="utf-8") as file:
    text = file.read()
print(text)
