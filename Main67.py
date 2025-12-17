# Graphical User Interface - GUI

from tkinter import *

# Now explaining the differences between windows and widgets:
### widgets = GUI elements: buttons, textboxes, labels, and images ###
### windows = serves as a container to hold or contain the widgets ###

window = Tk() # instantiate an instance of a window
window.geometry("800x600")
window.title("Erez's first GUI program")

icon = PhotoImage(file="IFSprite_default.png")
window.iconphoto(True, icon)

window.config(bg="#5cfcff") # can use the config function to make any changes to the window # bg is the background
# can use name of a color or a hexvalue

window.mainloop() # Places window on the computer screen (in the back), listen for events