# บทที่ 10 — เฉลยข้อ 2: สนามแบดให้เช่า
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def rent(hours, member=False):
    cost = hours * 120
    if member:
        cost -= 50
    return cost


hours = int(input("กี่ชั่วโมง: "))
normal = rent(hours)
special = rent(hours, member=True)
print(f"ทั่วไป {normal} บาท")
print(f"สมาชิกประหยัด {normal - special} บาท")
