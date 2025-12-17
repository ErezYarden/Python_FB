# rock paper scissors game

import random

while True:
    choices = ["rock","paper","scissors"]

    computer = random.choice(choices)
    player = None

    while player not in choices:
        player = input("Rock, paper, or scissors?: ").lower()

    if player == computer:
        print("computer: " + computer)
        print("player: " + player)
        print("\nIt is a tie!")
    elif player == "rock":
        if computer == "scissors":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe player wins!")
        elif computer == "paper":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe computer wins!")
    elif player == "paper":
        if computer == "rock":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe player wins!")
        elif computer == "scissors":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe computer wins!")
    elif player == "scissors":
        if computer == "paper":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe player wins!")
        elif computer == "rock":
            print("computer: " + computer)
            print("player: " + player)
            print("\nThe computer wins!")

    play_again_choices = ["yes", "no"]
    replay = None

    while replay not in play_again_choices:
        replay = input("\nDo you want to play again? (yes/no) : ").lower()

    if replay == "no":
        break

print("\nBye! Thank you for playing!")