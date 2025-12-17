# Grid geometry

from tkinter import *

# grid() = geometry manager that organizes widgets in a table-like structure in a parent container

def submit():
    submission = firstNameEntry.get() + " " + lastNameEntry.get() + " at " + emailEntry.get()
    print("Hello " + submission)
    firstNameEntry.delete(0, END)
    lastNameEntry.delete(0, END)
    emailEntry.delete(0, END)


window = Tk()

titleLabel = Label(window, text = "Enter your info", font = ("Arial", 25), )
titleLabel.grid(row = 0, column = 0, columnspan = 2)

firstNameLabel = Label(window, text = "First Name: ", width = 20, bg = "red")
firstNameLabel.grid(row=1, column = 0)
firstNameEntry = Entry(window)
firstNameEntry.grid(row = 1, column = 1)

lastNameLabel = Label(window, text = "Last Name: ", bg = "green")
lastNameLabel.grid(row=2, column = 0)
lastNameEntry = Entry(window)
lastNameEntry.grid(row = 2, column = 1)

emailLabel = Label(window, text = "Email: ", width = 30, bg ="blue")
emailLabel.grid(row=3, column = 0)
emailEntry = Entry(window)
emailEntry.grid(row = 3, column = 1)

submitButton = Button(window, text = "Submit", command = submit)
submitButton.grid(row = 4, column = 0, columnspan = 2)

window.mainloop()