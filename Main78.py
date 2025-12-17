# Opening a File
# File Dialog

from tkinter import *
from tkinter import filedialog

def openFile():
    filepath = filedialog.askopenfilename(initialdir="/Users/erezyarden/PycharmProjects/helloWorld",
                                          title = "Open File okay?",
                                          filetypes = (("text files", "*.txt"),
                                          ("all files", "*.*"))
                                          )
#    print(filepath)
    file = open(filepath, "r")
    print(file.read())
    file.close()

window = Tk()
button = Button(window,
                text = "Open",
                command = openFile,
                )
button.pack()
window.mainloop()
