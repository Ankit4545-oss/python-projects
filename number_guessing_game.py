import random
print("Welcome to the number guessing game : ")
print("Try your best to guess in less tries ")
tries = 0
computer_choice = random.randint(1,100)
while True:
    guess = int(input("Enter your choice : "))
    tries += 1
    if guess < computer_choice:
        print("Too low , Try again ! ")
    elif guess > computer_choice:
        print("Too high , Try again ! ")
    else:
        print(f"You won the game in {tries}")
        break