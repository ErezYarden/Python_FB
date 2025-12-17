# Canvas = a widget that is used to draw graphs, plots, images in a window

from tkinter import *

window = Tk()

canvas = Canvas(window, height = 500, width = 500)
# blueLine = canvas.create_line(0,0,500,500, fill = "blue", width = 5)
# redLine = canvas.create_line(0,500,500,0, fill = "red", width = 5)

# points = [250,0,500,500,0,500] # coordinates to be used to create a shape

# rectangle = canvas.create_rectangle(50,50,250,250, fill = "purple", )
# triangle = canvas.create_polygon(250,0,500,500,0,500, fill = "yellow", outline = "black", width = 5)
# canvas.create_polygon(points, fill = "yellow", outline = "black", width = 5) # shapes can also be created by inserting the points

# canvas.create_arc(0,0,500,500, fill = "green", style = "pieslice", start = 270, extent = 180)
# start uses degrees of shift # defaults at 0
# extent is how much of the arc is visible # defaults at 90

# Making a poke-ball
canvas.create_arc(0,0,500,500, fill = "red", extent = 180, width = 10)
canvas.create_arc(0,0,500,500, fill = "white", extent = 180, start = 180, width = 10)

canvas.create_oval(190,190,310,310, fill = "white", width = 10)

canvas.pack()


window.mainloop()