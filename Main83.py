# Window tabs

from tkinter import *
from tkinter import ttk

window = Tk()

notebook = ttk.Notebook(window) # Widget that manages a collection of windows and displays

tab1 = Frame(notebook) # New frame for tab 1
tab2 = Frame(notebook) # New frame for tab 2

notebook.add(tab1, text = "Tab 1")
notebook.add(tab2, text = "Tab 2")
notebook.pack(expand = True, # Expand = expands to fill any space not otherwise used
              fill = BOTH) # Fill = Fills space on X and Y axis

label1 = Label(tab1, text = "Hello this is Tab # 1", width = 50, height = 25)
label2 = Label(tab2, text = "Hello this is Tab # 2", width = 50, height = 25)
label1.pack()
label2.pack()

window.mainloop()