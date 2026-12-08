# บทที่ 12 — เฉลยข้อ 3: สมุดคำศัพท์
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def load_words():
    words = {}
    try:
        with open("words.txt", encoding="utf-8") as file:
            for line in file:
                word, meaning = line.strip().split(",")
                words[word] = meaning
    except FileNotFoundError:
        print("เริ่มสมุดใหม่")
    return words


def save_word(word, meaning):
    with open("words.txt", "a", encoding="utf-8") as file:
        file.write(f"{word},{meaning}\n")


words = load_words()
while True:
    word = input("คำศัพท์: ")
    if word == "จบ":
        break
    if word in words:
        print(words[word])
    else:
        meaning = input("ยังไม่มี แปลว่า: ")
        words[word] = meaning
        save_word(word, meaning)
print(f"มี {len(words)} คำ")
