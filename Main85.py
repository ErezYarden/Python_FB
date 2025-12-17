# Progress bar

from tkinter import *
from tkinter.ttk import *
import time

def start():
    GB = 100
    download = 0
    speed = 1
    while download < GB:
        time.sleep(0.05)
        progressBar["value"] += ((speed/GB) * 100)
        download += speed
        percent.set(str(int((download/GB)*100)) + "%")
        text.set(str(download) + "/" + str(GB) + "GB completed")
        window.update()
        window.update_idletasks()



#    task = 10
#    x = 0
#    while x < task:
#        time.sleep(1)
#        progressBar["value"] += 10
#        x += 1
#        percent.set(str(int((x/task)*100))+"%")
#        text.set(str(x) + "/" + str(task) + " tasks completed")
#        window.update_idletasks()
#        window.update()


window = Tk()

percent = StringVar()
text = StringVar()


progressBar = Progressbar(window, orient = "horizontal", length = 300, style = "green.Horizontal.TProgressbar")
progressBar.pack(pady = 10)

percentLabel = Label(window, textvariable = percent, ).pack()
taskLabel = Label(window, textvariable = text, ).pack()


button = Button(window, text = "Download", command = start, ).pack()

window.mainloop()