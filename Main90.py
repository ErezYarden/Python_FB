# Moving images with keys

from tkinter import *

def move_up(event):
#    label.place(x=label.winfo_x(), y = label.winfo_y()-10)
    canvas.move(myimage2,0,-10)

def move_down(event):
#    label.place(x=label.winfo_x(), y = label.winfo_y()+10)
    canvas.move(myimage2, 0, 10)
def move_left(event):
#    label.place(x=label.winfo_x()-10, y = label.winfo_y())
    canvas.move(myimage2, -10, 0)
def move_right(event):
#    label.place(x=label.winfo_x()+10, y = label.winfo_y())
    canvas.move(myimage2, 10, 0)

# window = Tk()
# starting with moving an image on a window

#window.bind('<w>', move_up)
#window.bind('<s>', move_down)
#window.bind('<a>', move_left)
#window.bind('<d>', move_right)

#window.bind('<Up>', move_up)
#window.bind('<Down>', move_down)
#window.bind('<Left>', move_left)
#window.bind('<Right>', move_right)

#myimage = PhotoImage(file = "/Users/erezyarden/PycharmProjects/helloWorld/Project 23 New Windows/racecar.png")
#label = (Label(window, image = myimage))
#label.place(x=0,y=0)

#window.geometry("500x500")
#window.mainloop()

window2 = Tk()
# moving images on a canvas

window2.bind('<w>', move_up)
window2.bind('<s>', move_down)
window2.bind('<a>', move_left)
window2.bind('<d>', move_right)

window2.bind('<Up>', move_up)
window2.bind('<Down>', move_down)
window2.bind('<Left>', move_left)
window2.bind('<Right>', move_right)

canvas = Canvas(window2, width = 500, height = 500)
canvas.pack()

photoimage = PhotoImage(file = "/Users/erezyarden/PycharmProjects/helloWorld/Project 23 New Windows/racecar.png")
myimage2 = canvas.create_image(0,0, image = photoimage, anchor = NW)


window2.mainloop()