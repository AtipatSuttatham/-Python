# บทที่ 10 — print กับ return ต่างกันอย่างไร
# © 2026 นายอธิภัทร สุตธรรม — MIT License

def add_print(a, b):
    print(a + b)


def add_return(a, b):
    return a + b


x = add_print(2, 3)
y = add_return(2, 3)
print(x)
print(y)
