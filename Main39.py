# Quiz Game

#-------------------#

import time

def new_game():

    guesses = []
    correct_guesses = 0
    question_number = 1


    for key in questions:


        print("-------------------")
        print(key)
        for i in options[question_number - 1]:
            time.sleep(0.45)
            print(i)
        time.sleep(0.7)
        guess = input("\nEnter what you think is the best response: (A, B, C, D): ")
        guess.upper()
        guesses.append(guess)

        correct_guesses += check_answer(questions.get(key), guess)
        question_number += 1
        time.sleep(1)

    display_score(correct_guesses, guesses)
#-------------------#
def check_answer(answer, guess):

    if answer == guess:
        time.sleep(0.75)
        print("thinking")
        time.sleep(0.75)
        print("...")
        time.sleep(0.75)
        print("CORRECT!\n")
        return 1
    else:
        time.sleep(0.75)
        print("thinking")
        time.sleep(0.75)
        print("...")
        time.sleep(0.75)
        print("WRONG!\n")
        return 0
#-------------------#
def display_score(correct_guesses, guesses):

    print("-------------------")
    print("RESULTS")
    print("-------------------")

    print("Answers: ", end="")
    for i in questions:
        print(questions.get(i), end=" ")
    print()

    print("Guesses: ", end="")
    for i in guesses:
        print(i, end=" ")
    print()

    score = int((correct_guesses / len(questions)) * 100)
    print("-------------------")
    print("Your Score Is : " + str(score))
#-------------------#
def play_again():

    response = input("\nDo you want to play again? (Yes or No): ")
    response = response.lower()

    if response == "yes":
        return True
    else:
        return False
#-------------------#

questions = {
    "Who created Python? \n": "A",
    "What year was Python created? \n": "B",
    "What comedy group was Python attributed to? \n": "C",
    "Is the Earth round? \n": "A"
}
# list of lists
# this is for the answers
options = [["A. Guido Van Rossum", "B. Elon Musk", "C. Bill Gates", "D. Mark Zuckerburg"],
           ["A. 1989", "B. 1991", "C. 2000", "D. 2016" ],
           ["A. Lonely Island", "B. Smosh", "C. Monty Python", "D. SNL"],
           ["A. Yes", "B. No", "C. Sometimes", "D. IDK"]]

new_game()

while play_again():
    time.sleep(1)
    print("\nStarting New Game...\n")
    time.sleep(3)
    new_game()

print("Thank you for playing!")