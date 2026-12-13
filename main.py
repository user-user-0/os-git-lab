import random


def generate_number(low, high):
    return random.randint(low, high)


low = 1
high = 100
secret = generate_number(low, high)
print(f"Угадай число от {low} до {high}")
