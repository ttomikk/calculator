def calculator():
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))

        print("Выберите операцию:")
        print("1 - сложение (+)")
        print("2 - вычитание (-)")
        print("3 - умножение (*)")
        print("4 - деление (/)")
        choice = input("Ваш выбор (1/2/3/4): ")

        if choice == "1":
            result = num1 + num2
            print(f"Результат: {num1} + {num2} = {result}")
        elif choice == "2":
            result = num1 - num2
            print(f"Результат: {num1} - {num2} = {result}")
        elif choice == "3":
            result = num1 * num2
            print(f"Результат: {num1} * {num2} = {result}")
        elif choice == "4":
            if num2 == 0:
                print("Ошибка: деление на ноль!")
            else:
                result = num1 / num2
                print(f"Результат: {num1} / {num2} = {result}")
        else:
            print("Ошибка: неверный выбор операции.")
    except ValueError:
        print("Ошибка: введено не число!")

calculator()