# บทที่ 05 — รวมทุกอย่าง: บัตรสมาชิกร้านกาแฟบ้านสวน
# © 2026 นายอธิภัทร สุตธรรม — MIT License

# 1. รับข้อมูล
name = input("ชื่อ: ").strip()
code = input("รหัสสมาชิก: ").strip().upper()
spent = float(input("ยอดซื้อสะสม: "))

# 2. จัดการข้อความ
branch = code[:2]
hidden = "****" + code[-2:]

# 3. แสดงผล
print(f"สมาชิก {name} สาขา {branch}")
print(f"รหัส {hidden}")
print(f"ยอดซื้อสะสม {spent:,.2f} บาท")
