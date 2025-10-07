dictionaryL = {}
dictionaryW = {}
userinput = str(input("Enter a section of text: ")).lower()

for char in userinput: #For every character in the string
    if char != ' ': #Skips whitespaces
        if char in dictionaryL: #Checks if the letter is already in dictionary
            dictionaryL[char] += 1 #Increases count by 1 if it is
        else:
            dictionaryL[char] = 1 #Adds letter to dictionary and increases count by 1 if it isnt found

print("\n\n",dictionaryL)

for word in userinput.split():
    if word in dictionaryW:
        dictionaryW[word] += 1
    else:
        dictionaryW[word] = 1

print("\n",dictionaryW, "\n")

for key, value in dictionaryW.items():
    print(key.ljust(7), "*" * value)