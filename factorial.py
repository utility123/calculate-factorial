#!/usr/bin/env python3

from math import factorial

FACTORIAL_RANGE = (1, 100)


def myfactorial(num: int) -> int:
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


def ask_for_number(prompt: str, check_number: bool) -> int:
    while True:
        try:
            number = int(input(prompt))
            if number <= 0:
                raise ValueError
            if check_number:
                conditions = [
                    lambda n: check_input_range(n, FACTORIAL_RANGE)
                ]
                if not check_number_conditions(number, conditions):
                    print("Условия не соблюдены")
                    continue

        except ValueError:
            print("Вы не ввели целое положительное число")
            continue

        return number


def check_input_range(number: int, input_range: tuple[int, int]) -> tuple[bool, str]:
    rule_description = f"Число должно быть в диапазоне {input_range[0]} - {input_range[1]}"
    if not input_range[0] <= number <= input_range[1]:
        return False, rule_description

    return True, rule_description


def check_number_conditions(number: int, conditions: list) -> bool:
    all_passed = True
    print("Проверка условий:")
    for condition in conditions:
        is_valid, description = condition(number)
        status = "[+]" if is_valid else "[-]"
        print(f"{status} {description}")
        if not is_valid:
            all_passed = False
        print()

    return all_passed


def main() -> None:
    try:
        number = ask_for_number("Введите целое положительное число: ", True)
        fact_result = factorial(number)
        print(f"Факториал {number} равен: {fact_result}")
    except (KeyboardInterrupt, EOFError):
        print("Программа завершена")


if __name__ == "__main__":
    main()
