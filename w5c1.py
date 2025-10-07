import math
number = 0
counter = 0
truced = 0
amount = int(input("How many numbers? "))
answers = []
final = []

# get and store as a list as many numbers as the user says
numbers = []
for i in range(amount):
    counter += 1
    number = float(input(f"Enter number {counter}: "))
    numbers.append(number)

# generate output for each number
headings = ["Number", "Floor", "Ceil", "Trunc"]
print(f"{headings[0]:10}, {headings[1]:<10}, {headings[2]:<10}, {headings[3]:<10}")
for number in numbers:
    counter += 1
    # number = float(input(f"Enter number {counter}: "))

    # print fixed width columns, for number plus all 3 functions
    print(f"{number:<10}, {math.floor(number):<10}, {math.ceil(number):<10}, {math.trunc(number):<10}")
    '''


    answers.append(number)  #number

    truced = math.floor(number) #Floor
    answers.append(truced)

    truced = math.ceil(number) #Ceil
    answers.append(truced)
    
    truced = math.trunc(number) #Trunc
    answers.append(truced)

    answers_as_string = " ".join(map(str, answers))

    final.append(answers_as_string)
    '''
    
counter = 0

print("Number   Floor   Ceil   Trunc",final)