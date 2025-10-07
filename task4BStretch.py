choice = 0
def main(): #Overall subroutine
    choice = 0
    choice = int(input("Enter 1 to play number mode. Enter 2 to play word mode: ")) #Game chooser menu

    def numbermode(): #Low/High number guessing game
        import random
        guessed = False
        attempts = 0
        number = random.randint(1,20)
        choice = 0

        print("Welcome to number mode!")

        print("Guess the number between 1 and 20")
        while guessed == False:
            uinput = int(input(""))
            attempts += 1
            if uinput == number: # Check if correct section
                guessed = True
                print("You guessed it! Good job! It took you", attempts, "attempts")
                attempts = 0
                break
            else:
                if uinput > number:
                    print("Too high, try again")
                else:
                    print("Too low, try again")



    def wordmode(): #Fruit guessing game
        import random
        guessed = False
        attempts = 0
        choice = 0
        
        print("Welcome to word mode!")
        fruits = ["apple", "banana", "cherry", "grape", "orange"] #Possible answers
        toguess = random.choice(fruits)

        print("Guess the fruit, enter your guess: ")

        while guessed == False: #Main loop
            uinput = str(input("")).lower()
            attempts += 1
            if uinput == toguess: #Check if correct sectio n
                guessed = True
                print("You guessed it! Good job! It took you", attempts, "attempts")
                break
            else:
                print("Incorrect, try again")
    #Section to send user to requested subroutine/game mode
    if choice == 1:  
        numbermode()
    else:
        wordmode()
    #asking the user whether they want to play again
    repick = str(input("Do you want to play again? (y/n): ")).upper()
    if repick == "Y":
        main()
    else:
        exit()
    
    


#Engage main routine to allow program to run
main()

