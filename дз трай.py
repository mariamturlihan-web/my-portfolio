try:
    user_input = input("Введитте число б на которой нужно разделить 100:")
    number = int(user_input)
    result = 100/number
    print(result)
except ValueError:
    print("ОШИБКА ЕП ПАШАМАТЬ ")
except ZeroDivisionError:
    print("ошибка !")
finally:
    print("Все свободен")