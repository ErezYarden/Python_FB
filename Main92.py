# Multiple Animations

from tkinter import *
from ClassFile import *
import time

window = Tk()

WIDTH = 500
HEIGHT = 500

canvas = Canvas(window, width=WIDTH, height=HEIGHT)
canvas.pack()

ball1 = Ball(canvas, 0, 0, 100, 1,1, "white")
ball2 = Ball(canvas, 0,0, 50, 4, 3, "light green")
ball3 = Ball(canvas, 0, 0 , 120, 2, 8, "orange")
ball4 = Ball(canvas, 250,250, 88, 6, 3, "blue")
ball5 = Ball(canvas, 100, 100, 53, 3, 3, "red")


while True:
    ball1.move()
    ball2.move()
    ball3.move()
    ball4.move()
    ball5.move()
    window.update()
    time.sleep(0.02)


window.mainloop()