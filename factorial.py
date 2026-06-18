#!/usr/bin/env python3


def myfactorial(num):
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


def main():
    user_input = input("Введите целое положительное число: ")
    try:
        number = int(user_input)
        if number < 0:
            raise ValueError("Вы не ввели целое положительное число")
        factorial = myfactorial(number)

        print(f"Факториал {user_input} равен: {factorial}")
    except ValueError:
        print("Вы не ввели целое положительное число")



if __name__ == "__main__":
    main()
