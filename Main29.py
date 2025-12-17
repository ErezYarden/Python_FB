import random

x=random.randint(1,6)
y=random.random()

myList = ["rock", "paper", "scissor"]
z = random.choice(myList)

# print(x)
# print(y)
# print(z)

cards = [2,3,4,5,6,7,8,9,10,"J","Q","K","A"]
random.shuffle(cards)

print(cards)