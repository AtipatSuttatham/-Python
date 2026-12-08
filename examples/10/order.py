# บทที่ 10 — ค่าเริ่มต้นและการระบุชื่อ
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def order(menu, cups=1, sweet=50):
    print(f"{menu} {cups} แก้ว หวาน {sweet}%")


order("ลาเต้")
order("โกโก้", 2)
order("ชาเย็น", sweet=25)
