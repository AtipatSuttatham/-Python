# บทที่ 12 — เขียนต่อท้าย
# © 2026 นายอธิภัทร สุตธรรม — MIT License

task = input("ต้องทำอะไร: ")
with open("note.txt", "a", encoding="utf-8") as file:
    file.write(f"{task}\n")
print("เพิ่มแล้ว")
