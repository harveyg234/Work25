lines = 0
characters = 0

smallesttemp = 0
smallesttemp2 = 0
smallestline = 0

largesttemp = 0
largesttemp2 = 0
largestline = 0

stripped = ""
lengths = []

fname = str(input("Enter the file name of a text file: "))
fname = fname + ".txt"
file = open(fname, 'r')

for char in file:
    lines = lines + 1

file.seek(0)
content = file.read()

print("Number of lines:", lines)
print("Total number of characters:", len(content))

file.seek(0)

for line in file:
    stripped = line.split(None, 1)[1].strip() if ' ' in line else ''
    lengths.append(stripped)

#print(lengths)

file.seek(0)
linesL = file.readlines()

smallesttemp = min(lengths)
largesttemp = max(lengths)
smallesttemp2 = lengths.index(smallesttemp)
largesttemp2 = lengths.index(largesttemp)
print("Smallest line:", linesL[smallesttemp2])
print("Largest line:", linesL[largesttemp2])