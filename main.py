import random


def generate_number(low, high):
    return random.randint(low, high)


def get_guess(low, high):
    while True:
        s = input(f"Введи число от {low} до {high}: ")
        try:
            num = int(s)
        except ValueError:
            print("Нужно ввести именно целое число!")
            continue

        if num < low or num > high:
            print(f"Число должно быть между {low} и {high}.")
        else:
            return num


low = 1
high = 100
secret = generate_number(low, high)
print(f"Угадай число от {low} до {high}")
