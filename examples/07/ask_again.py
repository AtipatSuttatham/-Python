# บทที่ 07 — while: ถามซ้ำจนกว่าจะตอบถูก
# © 2026 นายอธิภัทร สุตธรรม — MIT License

answer = input("เป็นสมาชิกไหม (y/n): ").strip().lower()
while answer != "y" and answer != "n":
    print("กรุณาตอบ y หรือ n")
    answer = input("เป็นสมาชิกไหม (y/n): ").strip().lower()
print(f"สมาชิก: {answer == 'y'}")
