# Обчислення факторіала числа від 0 до 10

number = int(input("Введіть число від 0 до 10: "))

if number < 0 or number > 10:
    print("Помилка! Потрібно ввести число від 0 до 10.")
else:
    factorial = 1

    print(f"Обчислення факторіала числа {number}:")

    if number == 0:
        print("0! = 1")
    else:
        for i in range(1, number + 1):
            factorial = factorial * i
            print(f"Крок {i}: множимо на {i}, результат = {factorial}")

        print(f"{number}! = {factorial}")
        