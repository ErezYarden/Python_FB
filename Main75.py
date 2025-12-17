# Message Box

from tkinter import *
from tkinter import messagebox # import messagebox library

def click():
#    messagebox.showinfo(title = "This is an info message box", message = "You are a person")
#     while(True):
#         messagebox.showwarning(title="Warning", message="You have a virus") How to spam warnings
#    messagebox.showerror(title = "Error", message = "something went wrong")

#    if messagebox.askokcancel(title = "ask ok cancel", message = "Do you wish to continue?"):
#        print("You wished to continue")
#    else:
#        print("You wished to cancel")

#    if messagebox.askretrycancel(title="ask retry cancel", message="Do you wish to retry to continue?"):
#        print("You wished to retry to continue")
#    else:
#        print("You wished to retry to cancel")

#    if messagebox.askyesno(title="ask yes or no", message="Do you like ice cream?"):
#        print("I also like ice cream!")
#    else:
#        print("Why do you like ice cream?")

#    answer = messagebox.askquestion(title = "Question", message = "Do you like Pie?")
#    if (answer == "yes"):
#        print("I like pie too!")
#    else:
#        print("Why no like pie?")

    answer = messagebox.askyesnocancel(title = "Yes No Cancel", message = "Do you like to code?", icon = "info")
    if (answer == True):
        print("You like to code! :)")
    elif (answer == False):
        print("You don't like to code! :(")
    else:
        print("You don't want to answer")


window = Tk()

button = Button(window, command = click, text = "click me")
button.pack()


window.mainloop()