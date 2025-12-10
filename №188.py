print("Ввод:")
a = int(input())
b = int(input())
c = int(input())
d = int(input())
if d > b:
    cost = a + (d - b) * c
else:
    cost = a
print("\nРезультат:")
print(cost)
