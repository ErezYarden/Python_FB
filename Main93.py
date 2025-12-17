# Clock Program

from tkinter import *
from time import *

def update():
    timeString = strftime("%I:%M:%S")
    timeLabel.config(text=timeString)

    dayString = strftime("%A")
    dayLabel.config(text=dayString)

    dateString = strftime("%B %d, %Y")
    dateLabel.config(text=dateString)

    window.after(1000, update)


window = Tk()

timeLabel = Label(window, font = ("Helvetica", 50,), fg = "#000000",)
timeLabel.pack()

dayLabel = Label(window, font = ("Ink Free", 50, "italic"), fg = "#FF0000",)
dayLabel.pack()

dateLabel = Label(window, font = ("Ink Free", 50,),)
dateLabel.pack()

update()

window.mainloop()


