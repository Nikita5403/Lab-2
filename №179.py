def signal(t: int) -> str:
    m = t % 6
    if m == 0:
        m = 6
    if 1 <= m <= 3:
        return "green"
    elif m == 4:
        return "yellow"
    else:
        return "red"
print("Вхідні дані:")
line = input().strip()
try:
    nums = list(map(int, line.split()))
except ValueError:
    print("Невірний ввід. Введіть цілі числа через пробіли або в окремих рядках.")
    raise
if not nums:
    print("\nВихідні дані:")
else:
    print("\nВихідні дані:")
    for t in nums:
        print(signal(t))