# บทที่ 10 — ส่งกลับสองค่า
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def low_high(temps):
    return min(temps), max(temps)


low, high = low_high([31, 28, 34])
print(f"ต่ำสุด {low} สูงสุด {high}")
