# Checkboxes

from tkinter import *

def display():
#     if x.get()==1: # only necessary if binary (and num values)
#     if x.get(): # only necessary if boolean
    if x.get()== "YES":
       print("You agree!")
    else:
       print("You do not agree! :(")

window = Tk()

# x = IntVar() # Only works if on/off values are binary
# x = BooleanVar() # Only works if on/off values are boolean
x = StringVar()

photo = PhotoImage(file="character2.png")
check_button = Checkbutton(window,
                           text="I agree to something",
                           variable=x,
#                           onvalue=1,
#                           offvalue=0,
#                           onvalue=True,
#                           offvalue=False,
                           onvalue="YES",
                           offvalue="NO",
                           command=display,
                           font=("Arial", 20, "bold"),
                           fg="#00FF00",
                           bg="white",
                           activeforeground="#00FF00",
                           activebackground="white",
                           padx=25,
                           pady=10,
                           image=photo,
                           compound="left"
                           )


check_button.pack()
window.mainloop()

