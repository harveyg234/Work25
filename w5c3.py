import math

def is_square(n):
    return n == math.ceil(n)

uinput = float(input("Enter a number (0 to quit): "))
if uinput == 0:
    print("Goodbye!")
    exit()
else:
    result = math.sqrt(uinput)
    overallres = is_square(result)
if overallres:
    print(uinput, "is a perfect square")
else:
    print(uinput, "is not a perfect square")