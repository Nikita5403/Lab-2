while True:
    a = input("A:").strip()
    if a == "":
        break
    b = input("B:").strip()
    if b == "":
        break
    op = input("Операція (+ - * / // %  pow)").strip()
    if op == "":
        break
    a = float(a)
    b = float(b)
    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        res = "Помилка: ділення на нуль" if b == 0 else a / b
    elif op == "//":
        res = "Помилка: ділення на нуль" if b == 0 else a // b
    elif op == "%":
        res = "Помилка: ділення на нуль" if b == 0 else a % b
    elif op == "pow" or op == "":
        res = a ** b
    else:
        res = "Помилка: невідома операція"
    print("RESULT:", res)
    print("-" * 20)