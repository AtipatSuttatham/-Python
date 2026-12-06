# บทที่ 03 — ตัวดำเนินการตรรกะ and or not
# © 2026 นายอธิภัทร สุตธรรม — MIT License

total = 180
is_member = True

# ส่วนลดสมาชิก: ต้องเป็นสมาชิก และซื้อครบ 150 บาท
print(is_member and total >= 150)

# ส่งฟรี: ซื้อครบ 300 บาท หรือเป็นสมาชิก
print(total >= 300 or is_member)

print(not is_member)
