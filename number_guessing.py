import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 100)

attempts = 0
score = 100

while True:

    try:
        guess = int(input("Guess a number between 1 and 100: "))

        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed correctly!")
            break

        elif guess < secret_number:
            print("Your guess is too low!")

        else:
            print("Your guess is too high!")

        score = score - 10

    except ValueError:
        print("Please enter a valid number!")

print("Total attempts:", attempts)
print("Your score:", max(score, 0))