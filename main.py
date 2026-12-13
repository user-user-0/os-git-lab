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


def check_answer(guess, secret):
    if guess < secret:
        print("Загаданное число больше")
        return False
    elif guess > secret:
        print("Загаданное число меньше")
        return False
    else:
        print("Угадал!")
        return True


low = 1
high = 100
secret = generate_number(low, high)
tries = 0

print(f"Компьютер загадал число от {low} до {high}.")

while True:
    guess = get_guess(low, high)
    tries += 1
    if check_answer(guess, secret):
        print(f"Количество попыток: {tries}")
        break
