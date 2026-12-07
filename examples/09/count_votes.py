# บทที่ 09 — นับจำนวนด้วยดิกชันนารี
# © 2026 นายอธิภัทร สุตธรรม — MIT License

votes = ["แมว", "หมา", "แมว", "ปลา", "แมว"]
counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1
print(counts)
