# Animations

from tkinter import *
import time

# constants
WIDTH = 500
HEIGHT = 500
# a constant is a variable/ value that you don't plan on changing
# common practice is that constants are in all uppercase

# Now giving the image a x speed and a y speed

xVelocity = 3
yVelocity = 2

window = Tk()

canvas = Canvas(window, width = WIDTH, height = HEIGHT)
canvas.pack()

backgroundPhoto = PhotoImage(file="space.png")
background = canvas.create_image(0, 0, image=backgroundPhoto, anchor=NW)

photoimage = PhotoImage(file="UFO.png")
myimage = canvas.create_image(0,0, image = photoimage, anchor = NW)

image_width = photoimage.width()
image_height = photoimage.height()

# can also use while running:
while True:
    coordinates = canvas.coords(myimage)
    print(coordinates)
    if (coordinates[0] >= (WIDTH-image_width) or coordinates[0] < (0) ):
        xVelocity = xVelocity * -1
    if (coordinates[1] >= (HEIGHT-image_height) or coordinates[1] < (0) ):
        yVelocity = yVelocity * -1
    canvas.move(myimage,xVelocity,yVelocity)
    window.update()
    time.sleep(0.01)


window.mainloop()
