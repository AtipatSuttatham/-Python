# บทที่ 12 — อ่านทีละบรรทัด (รัน write_note.py ก่อน)
# © 2026 นายอธิภัทร สุตธรรม — MIT License

number = 1
with open("note.txt", encoding="utf-8") as file:
    for line in file:
        print(number, line.strip())
        number += 1
