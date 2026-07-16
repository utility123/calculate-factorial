#!/usr/bin/env python3

from math import factorial
from functools import cache


FACTORIAL_RANGE = (1, 100)


def myfactorial(num: int) -> int:
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


@cache
def get_cached_factorial(n):
    return factorial(n)


def ask_for_number(prompt: str, conditions: list | None) -> int:
    """
    Спрашивает ввод числа. При `conditions` проверяет по заданным условиям.

    Args:
        `prompt`: строка запроса ввода у пользователя
        `conditions`: список функций, по которому нужно проверить соответствие введенного числа на правильность
    Returns:
        `number`: введённое пользователем число
    """
    while True:
        try:
            number = int(input(prompt))
            if number <= 0:
                raise ValueError
            if conditions and not check_number_conditions(number, conditions):
                print("Условия не соблюдены")
                continue

        except ValueError:
            print("Вы не ввели целое положительное число (Ctrl + C для выхода)")
            continue

        return number


def check_input_range(number: int, input_range: tuple[int, int]) -> tuple[bool, str]:
    """
    Проверяет, находится ли число `number` в заданном диапазоне `input_range` (включительно)

    Args:
        `number`: число для проверки
        `input_range`: диапазон для проверки
    Returns:
        Кортеж, содержащий результат проверки и описание правила
    """
    rule_description = f"Число должно быть в диапазоне {input_range[0]} - {input_range[1]}"
    if not input_range[0] <= number <= input_range[1]:
        return False, rule_description

    return True, rule_description


def check_number_conditions(number: int, conditions: list) -> bool:
    """
    Проверяет число на соответствие списку заданных условий

    Args:
        `number`: число для проверки
        `conditions`: список функций, которые будут проверять число
    Returns:
        `all_passed`: были ли пройдены все проверки
    """
    all_passed = True
    print("\nПроверка условий:")
    for condition in conditions:
        is_valid, description = condition(number)
        status = "[+]" if is_valid else "[-]"
        print(f"{status} {description}")
        if not is_valid:
            all_passed = False
        print()

    return all_passed


def main() -> None:
    conditions = [
        lambda n: check_input_range(n, FACTORIAL_RANGE)
    ]
    print("Вычисление факториала\n")
    while True:
        try:
            number = ask_for_number("Введите целое положительное число: ", conditions)
            fact_result = get_cached_factorial(number)
            print(f"Факториал {number} равен: {fact_result}\n")
        except (KeyboardInterrupt, EOFError):
            print("Программа завершена")
            break


if __name__ == "__main__":
    main()
