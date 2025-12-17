# Color Chooser

from tkinter import *
from tkinter import colorchooser # submodule

def click():
#    color = colorchooser.askcolor()  # assigns color to a variable
#    print(color)
#    colorHex = color[1]   # assigns element at index 1 to a variable
#    print(colorHex)
#    window.config(bg = colorHex) # Change the background color
# can also be written on 1 line of code like this
    window.config(bg = colorchooser.askcolor()[1])


window = Tk()
window.geometry("420x420")
button = Button(window, text = "Click Me", command = click)
button.pack()



window.mainloop()