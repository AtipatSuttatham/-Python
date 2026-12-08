# บทที่ 10 — return แล้วจบฟังก์ชันทันที
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def ticket(age):
    if age < 12:
        return 80
    if age >= 60:
        return 100
    return 160


for age in [8, 12, 60]:
    print(age, ticket(age))
