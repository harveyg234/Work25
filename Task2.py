vowels = ["a","e","i","o","u"]
consts = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]

vowelcount = 0
constcount = 0
elsecount = 0
result = 0

userinput = str(input("Enter some text: "))

def identify(char):
    global vowelcount
    global constcount
    global elsecount
    if char in vowels:
        vowelcount = vowelcount + 1
    elif char in consts:
        constcount = constcount + 1
    else:
        elsecount = elsecount + 1

for char in userinput:
    identify(char)

print("There is: \n\nVowels: ",vowelcount,"\nConstanants:",constcount ,"\nWhitespace/Punctutation:", elsecount)
