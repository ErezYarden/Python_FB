# Snake Game In Python

from tkinter import *
import random

GAMEWIDTH = 700
GAMEHEIGHT = 700
SPEED = 150
SPACESIZE = 25
BODYPARTS = 3
SNAKECOLOR = "#00FF00"
FOODCOLOR = "#FF0000"
BACKGROUNDCOLOR = "#000000"

class Snake:
    def __init__(self):

        self.bodysize = BODYPARTS

        a = random.randint(0, int((GAMEWIDTH / SPACESIZE) - 1)) * SPACESIZE
        b = random.randint(0, int((GAMEHEIGHT / SPACESIZE) - 1)) * SPACESIZE

        self.coordinates = []
        self.squares = []

        for i in range(0, BODYPARTS):
            self.coordinates.append([a, b])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACESIZE, y + SPACESIZE, outline = "", fill=SNAKECOLOR)
            self.squares.append(square)

class Food:
    def __init__(self):

        x = random.randint(0, int((GAMEWIDTH / SPACESIZE) -1)) * SPACESIZE
        y = random.randint(0, int((GAMEHEIGHT / SPACESIZE) -1)) * SPACESIZE

        self.coordinates = [x, y]

        canvas.create_oval(x, y, (x + SPACESIZE), (y + SPACESIZE), outline = "" , fill = FOODCOLOR, tag = "food")

def nextTurn(snake, food):

    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACESIZE
    elif direction == "down":
        y += SPACESIZE
    elif direction == "left":
        x -= SPACESIZE
    elif direction == "right":
        x += SPACESIZE

    snake.coordinates.insert(0, (x,y))

    square = canvas.create_rectangle(x,y, x + SPACESIZE, y + SPACESIZE, fill = SNAKECOLOR,)
    snake.squares.insert(0,square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score

        score += 1

        label.config(text = "Score: {}".format(score))

        canvas.delete("food")

        food = Food()
    else:
        del snake.coordinates[-1]

        canvas.delete(snake.squares[-1])

        del snake.squares[-1]

    if checkColision(snake):

        gameOver()

    else:
        window.after(SPEED, nextTurn, snake, food)

def changeDirection(newDirection):

    global direction

    if newDirection == "left":
        if direction != "right":
            direction = newDirection

    elif newDirection == "right":
        if direction != "left":
            direction = newDirection


    elif newDirection == "up":
        if direction != "down":
            direction = newDirection

    elif newDirection == "down":
        if direction != "up":
            direction = newDirection

def checkColision(snake):

    x, y = snake.coordinates[0]

    if x < 0 or x>= GAMEWIDTH:
        print("Game Over")
        return True

    elif y < 0 or y>= GAMEHEIGHT:
        print("Game Over")
        return True

    for bodysize in snake.coordinates[1:]:
        if x == bodysize[0] and y == bodysize[1]:
            print("Game Over")
            return True

    return False

def gameOver():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                       font = ("Helvetica", 65), text = "Game Over", fill = "red", tag = "gameover")

window = Tk()
window.title("Snake Game")
window.resizable(False, False)

score = 0
direction = 'down'

label = Label(window, text = "Score: {}".format(score), font = ("Helvetica", 40))
label.pack()

canvas = Canvas(window, bg = BACKGROUNDCOLOR, width = GAMEWIDTH, height = GAMEHEIGHT)
canvas.pack()

window.update()

windowWidth = window.winfo_width()
windowHeight = window.winfo_height()
screenWidth = window.winfo_screenwidth()
screenHeight = window.winfo_screenheight()

x = int((screenWidth / 2) - (windowWidth / 2))
y = int((screenHeight / 2) - (windowHeight / 2))

window.geometry(f"{windowWidth}x{windowHeight}+{x}+{y}")

window.bind("<Left>", lambda event: changeDirection("left"))
window.bind("<Right>", lambda event: changeDirection("right"))
window.bind("<Up>", lambda event: changeDirection("up"))
window.bind("<Down>", lambda event: changeDirection("down"))
window.bind("<a>", lambda event: changeDirection("left"))
window.bind("<d>", lambda event: changeDirection("right"))
window.bind("<w>", lambda event: changeDirection("up"))
window.bind("<s>", lambda event: changeDirection("down"))

snake = Snake()
food = Food()

nextTurn(snake, food)

window.mainloop()