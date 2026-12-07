# บทที่ 09 — เปรียบเทียบสองเซ็ต
# © 2026 นายอธิภัทร สุตธรรม — MIT License

monday = {"กานดา", "วิทย์", "ใบเตย"}
tuesday = {"วิทย์", "ใบเตย", "ต้นน้ำ"}
print(len(monday & tuesday))
print(len(monday | tuesday))
print(monday - tuesday)
print(tuesday - monday)
