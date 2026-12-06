# บทที่ 03 — แบ่งคุกกี้ใส่กล่อง ด้วย // และ %
# © 2026 นายอธิภัทร สุตธรรม — MIT License

cookies = 50          # อบได้ 50 ชิ้น
per_box = 6           # กล่องละ 6 ชิ้น

full_boxes = cookies // per_box
left_over = cookies % per_box

print("ได้", full_boxes, "กล่องเต็ม")
print("เหลือ", left_over, "ชิ้น")
