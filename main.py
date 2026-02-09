import math

while True:
    try:
        number = int(input("Введите положительное целое число: "))
        if number < 0:
            print("Ошибка: число должно быть положительным")
            continue
        break
    except ValueError:
        print("Ошибка: введите целое число")

print(f"Факториал числа {number} равен {math.factorial(number)}")
