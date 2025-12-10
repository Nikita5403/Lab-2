def format_price(n):
    hryvnias = n // 100
    kopecks = n % 100

    if kopecks == 0:
        return str(hryvnias)
    return f"{hryvnias} {kopecks}"
print("=== Ввід даних ===")
print("Введіть числа у копійках (порожній рядок — завершити):")
numbers = []
while True:
    s = input()
    if s == "":     # пустой Enter — закончить ввод
        break
    if s.isdigit():
        numbers.append(int(s))
print("\n=== Вихідні дані ===")
for n in numbers:
    print(format_price(n))