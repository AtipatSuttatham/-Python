# บทที่ 08 — เพิ่ม แก้ และลบข้อมูลในลิสต์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

items = ["นม", "ไข่"]
items.append("ขนมปัง")
items.insert(0, "กาแฟ")
items[1] = "นมถั่วเหลือง"
items.remove("ไข่")
print(items)
last = items.pop()
print(last)
print(items)
