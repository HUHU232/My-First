import time
import random
answer = random.randint(1, 100)
inp = input("Enter the number you guess: ")
while True:
    if int(inp) == answer:
        print("Congratulations! You guessed the number.")
        break
    elif int(inp) < answer:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    inp = input("Enter the number you guess: ")