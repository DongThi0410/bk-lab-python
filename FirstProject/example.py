import random

number_to_guess = random.randint(1, 100)
guess = None
attempts = 0
print("welcome to numb guesss game")
while guess != number_to_guess:
    guess = int(input("enter ur guess :"))
    attempts += 1 
    if guess < number_to_guess:
        print("too low")
    elif guess> number_to_guess:
        print("too high")
    else:
        print(f"congratulation")