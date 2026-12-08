# บทที่ 11 — ดูข้อความของ error ด้วย as
# © 2026 นายอธิภัทร สุตธรรม — MIT License

try:
    number = int("ห้า")
except ValueError as error:
    print("เกิดปัญหา:", error)
