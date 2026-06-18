#!/usr/bin/env python3


def myfactorial(num):
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


def main():
    user_input = int(input("Введите положительное целое число: "))
    factorial = myfactorial(user_input)

    print(f"Факториал {user_input} равен: {factorial}")


if __name__ == "__main__":
    main()
