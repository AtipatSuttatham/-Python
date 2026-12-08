# บทที่ 11 — try และ except
# © 2026 นายอธิภัทร สุตธรรม — MIT License

try:
    age = int(input("อายุ: "))
    print(f"ปีหน้าอายุ {age + 1}")
except ValueError:
    print("พิมพ์ตัวเลขเท่านั้น")
print("จบโปรแกรม")
