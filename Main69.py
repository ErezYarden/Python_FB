from tkinter import *

# button = it gets clicked, then something happens


count = 0
def click():
    global count
    count += 1
    print("You clicked the button", count," times! :)")

window = Tk()

photo = PhotoImage(file="LikeButton.jpeg")

button = Button(window,
                text="Click Me!",
                command=click,
                font=("Comic Sans MS", 30, "italic" and "bold"),
                fg="#00ff00",
                bg="black",
                activeforeground="#00ff00",
                activebackground="black",
                state="active",
                image=photo,
                compound="bottom",
                )
# functions in the command line get callbacks, so they do not need the parenthesis

button.pack()

# I had something to say here, but I guess I forgot it. Make sure to place a new note if I remember.


window.mainloop()

