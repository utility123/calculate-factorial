#!/usr/bin/env python3


def myfactorial(num):
    fact = 1
    for number in range(2, num +1):
        fact *= number

    return fact


def main():
    user_input = input("Введите положительное целое число: ")


if __name__ == "__main__":
    main()
