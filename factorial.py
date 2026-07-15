#!/usr/bin/env python3

from math import factorial


def myfactorial(num):
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


def ask_for_number(prompt):
    while True:
        try:
            number = int(input(prompt))
            if number <= 0:
                raise ValueError

        except ValueError:
            print("Вы не ввели целое положительное число")
            continue

        return number


def check_input_range(number: int, range: tuple[int, int]) -> bool:
    if not range[0] <= number <= range[1]:
        return False

    return True


def main():
    try:
        number = ask_for_number("Введите целое положительное число: ")
        fact_result = factorial(number)
        print(f"Факториал {number} равен: {fact_result}")
    except (KeyboardInterrupt, EOFError):
        print("Программа завершена")

if __name__ == "__main__":
    main()
