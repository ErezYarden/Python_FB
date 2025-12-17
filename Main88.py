# Mouse Events

from tkinter import *

def doSomething(event):
    print("Mouse Coordinates: " + str(event.x) + ", " + str(event.y))

window = Tk()

# window.bind("<Button-1>", doSomething) # Left Mouse Click
# window.bind("<Button-2>", doSomething) # (I think right click on track pad for MacOs) Allegedly Scroll Wheel Click
# window.bind("<Button-3>", doSomething) # (I think Scroll Wheel Click on MacOs) Allegedly Right Mouse Click

# window.bind("<ButtonRelease>", doSomething) # Works when click is released - instead of when click occurs
# window.bind("<Enter>", doSomething) # Enter the window
# window.bind("<Leave>", doSomething) # Leave the window
window.bind("<Motion>", doSomething) # Where the mouse moved

window.geometry("300x300")
window.mainloop()
