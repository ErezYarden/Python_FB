# New Windows

from tkinter import *

def create_window():
     new_window = Tk() # Tk = New independent window
     # Toplevel() = New window 'on top' of other windows. Linked to a 'bottom' window
     # top level windows is like Jenga, Top ones can be removed without killing the stack, but not vice versa

     old_window.destroy()  # closes out of the old window

old_window = Tk()

button = Button(old_window, text = "create new window", command = create_window)
button.pack()


old_window.mainloop()