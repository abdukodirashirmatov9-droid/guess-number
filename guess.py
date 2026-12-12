import random

print("Guess the number")
n = random.randint(0, 10)
guesses = 0
while guesses < 3:
    guess = int(input("guess a number between 0 and 10: "))
    if guess == n:
        print("Нашли число")
        break
    guesses += 1
else:
    print("Проиграли")
