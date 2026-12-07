# บทที่ 08 — ลิสต์เดียวสองชื่อ กับการทำสำเนา
# © 2026 นายอธิภัทร สุตธรรม — MIT License

today = ["ลาเต้", "ชาเย็น"]
tomorrow = today
tomorrow.append("โกโก้")
print(today)

today = ["ลาเต้", "ชาเย็น"]
tomorrow = today.copy()
tomorrow.append("โกโก้")
print(today)
