# RadioButtons = Similar to checkbox, but you can only select one from a group

from tkinter import *


food = ["Pizza", "Hamburger", "Hot Dog"]

def order():
    if x.get() == 0:
        print("You order a Pizza")
    elif x.get() == 1:
        print("You order a Hamburger")
    else:
        print("You order a Hot Dog")

window = Tk()

pizzaImage = PhotoImage(file="food1.png")
hamburgerImage = PhotoImage(file="food2.png")
hotdogImage = PhotoImage(file="food3.png")
foodImages = [pizzaImage, hamburgerImage, hotdogImage]

x = IntVar()
label = Label(window, text = "Erez's GUI Food Menu", font = ("Times New Roman", 20, "italic", "bold", "underline"), relief = "ridge", padx = 10, pady = 10, compound = "top", bg = "black", fg = "#00ff00")
label.pack()


for index in range(len(food)):
    radio_button = Radiobutton(window,
                               text = food[index], # adds text to radio buttons
                               variable = x, # groups radio buttons together if they share the same variable
                               value = index, # assigns each radio button a different value
                               padx = 60, # adds padding on the x axis
                               pady = 60, # adds padding on the y axis
                               font = ("Impact", 25), # sets the font to the radiobutton options
                               image = foodImages[index], # adds image to radiobutton
                               compound = "left", # adds image and text together (side by side # left = which side they are combined on
                               indicatoron = False , # eliminates cirle indicators
                               width = 375, # sets the width of the radiobuttons
                               command = order, # set command of radiobutton to a function
                               )

    radio_button.pack(anchor=W)

window.mainloop()

