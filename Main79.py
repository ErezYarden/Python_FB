# Save a File
# File Dialog

from tkinter import *
from tkinter import filedialog

def saveFile():
    file = filedialog.asksaveasfile(defaultextension = ".txt",
                                    filetypes = [("Text Files", "*.txt"),
                                                 ("HTML Files",".html"),
                                                 ("Python Files",".py"),
                                                 ("All files","*.*")]
                                    )
    if file is None:
        return
#    filetext = str(text.get("1.0", END)) # saves the file's text from my text I wrote on the GUI
    filetext = input("Enter some text: ") # saves the file's text from my input
    file.write(filetext)
    file.close()

window = Tk()


button = Button(window, text="Save", command = saveFile)
button.pack()

text = Text(window)
text.pack()
window.mainloop()
