# บทที่ 12 — รับมือเมื่อไม่มีไฟล์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

try:
    with open("diary.txt", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("ยังไม่มีไฟล์ diary.txt")
