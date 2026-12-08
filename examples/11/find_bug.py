# บทที่ 11 — ใช้ print หาจุดผิด (โปรแกรมนี้ตั้งใจให้คิดผิด)
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def total_price(prices):
    total = 0
    for price in prices:
        total = price
        print("ตรวจ", price, total)
    return total


print(total_price([40, 55, 30]))
