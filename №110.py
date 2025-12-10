print("Ввід:")
m1 = float(input())
v1 = float(input())
m2 = float(input())
v2 = float(input())

rho1 = m1 / v1
rho2 = m2 / v2
print("\nРезультат:")
if rho1 > rho2:
    print("Більшу густину має тіло з параметрами:", m1, v1)
else:
    print("Більшу густину має тіло з параметрами:", m2, v2)