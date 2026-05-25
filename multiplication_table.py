# Таблиця множення для числа, яке вводить користувач

number = int(input("Введіть число: "))

print(f"Таблиця множення для числа {number}:")

for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")


print()
print("Повна таблиця множення від 1 до 10:")

# Верхній рядок з числами
print("    ", end="")

for i in range(1, 11):
    print(f"{i:4}", end="")

print()

# Основна таблиця множення
for i in range(1, 11):
    print(f"{i:4}", end="")

    for j in range(1, 11):
        result = i * j
        print(f"{result:4}", end="")

    print()