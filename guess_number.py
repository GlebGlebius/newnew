import random

random_number = random.randint(1, 100)

print("Угадайте число от 1 до 100!")

while True:
    guess = int(input("Введите число: "))

    if random_number < guess:
        print('Меньше')

    elif random_number > guess:
        print('Больше')

    else:
        print('Верно!')
        break
    
