import random
guessed = False
attempts = 0
number = random.randint(1,20)

print("Guess the number between 1 and 20")

while guessed == False:
    uinput = int(input(""))
    attempts += 1
    if uinput == number:
        guessed = True
        print("You guessed it! Good job! It took you", attempts, "attempts")
        attempts = 0
        break
    else:
        if uinput > number:
            print("Too high, try again")
        else:
            print("Too low, try again")