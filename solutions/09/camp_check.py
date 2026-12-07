# บทที่ 09 — เฉลยข้อ 3: เช็กชื่อเข้าค่าย
# © 2026 นายอธิภัทร สุตธรรม — MIT License

members = {"กานดา", "วิทย์", "ใบเตย", "ต้นน้ำ"}
counts = {}

while True:
    name = input("ชื่อ (Enter เพื่อจบ): ").strip()
    if name == "":
        break
    if name not in members:
        print("ไม่มีชื่อในค่าย")
        continue
    counts[name] = counts.get(name, 0) + 1

for name, times in counts.items():
    print(f"{name} เช็กชื่อ {times} ครั้ง")

missing = members - set(counts)
if len(missing) == 0:
    print("มาครบทุกคน")
for name in sorted(missing):
    print(f"ยังไม่มา {name}")
