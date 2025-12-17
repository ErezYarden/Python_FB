from tkinter import *

# entry widget = A textbox that accepts a single line of user input


def submit():
    username = entry.get()
    print("Hello " + username + "!")
    # entry.config(state=DISABLED) Blocks any further changes to our entry


def delete():
    entry.delete(0, END)

def backspace():
    entry.delete(len(entry.get())-1, END)


window = Tk()

entry = Entry(window,
              font=("Arial",50),
              fg= "#00FF00",
              bg= "black",
              # show="*"
              )
entry.pack()
# entry.insert(0, "Spongebob") # Inserts pre-existing text
# show="*" # hides the text and replaces with *

submit_button = Button(window,
                text="Submit",
                command=submit)
submit_button.pack(side="right")

delete_button = Button(window,
                text="Delete",
                command=delete)
delete_button.pack(side="right")

backspace_button = Button(window,
                text="Backspace",
                command=backspace)
backspace_button.pack(side="right")

window.mainloop()

