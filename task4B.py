import random
guessed = False
attempts = 0

fruits = ["apple", "banana", "cherry", "grape", "orange"]
toguess = random.choice(fruits)

print("Guess the fruit, enter your guess: ")

while guessed == False:
    uinput = str(input("")).lower()
    attempts += 1
    if uinput == toguess:
        guessed = True
        print("You guessed it! Good job! It took you", attempts, "attempts")
        break
    else:
        print("Incorrect, try again")