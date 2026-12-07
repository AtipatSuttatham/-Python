# บทที่ 05 — ทำความสะอาดคำตอบของผู้ใช้
# © 2026 นายอธิภัทร สุตธรรม — MIT License

answer = input("เป็นสมาชิกไหม (y/n): ")
is_member = answer.strip().lower() == "y"
print(f"สมาชิก: {is_member}")
