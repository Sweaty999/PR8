# Числова піраміда від 1 до 5

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")

    print()


print()
print("Піраміда з вирівнюванням по центру:")

for i in range(1, 6):
    spaces = 5 - i

    for s in range(spaces):
        print(" ", end="")

    for j in range(1, i + 1):
        print(j, end=" ")

    print()
    