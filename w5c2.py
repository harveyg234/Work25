import random
names = ["Ava", "Ben", "Cara", "Dan", "Ella", "Finn", "Grace"]
winners = []
def pick_winners():
    uinput = int(input("How many winners do you want to pick? "))
    winners.append(random.sample(names, k=uinput))
    print(" The winners are: ",winners)

pick_winners()