from tkinter import *

# Label = an area widget that holds text and/or an image within a window

window = Tk()
window.title("Erez's second GUI")
# window.geometry("600x600")

photo=PhotoImage(file="IFSprite_default.png")


label = Label(window,
              text = "Can anyone see this",
              font=("Arial",40,"bold"),
              fg="#00ff00",
              bg = "black",
              relief="ridge",
              bd=10,
              padx=20,
              pady=20,
              image=photo,
              compound="bottom")

# the window is acting as the container
# with commas, I can pass options - which are key word arguments
### I am having some issues with the photo and the text (in theory the compound function is there to help me)
### I don't know why if I have the compound function both get blocked out
### I can not see both my image and my text

# text - adds text
# font - font of the text, size, and proponents of the text
# fg - text color
# bg - background color
# relief - border type
# bd - border size
# padx & pady - padding around the text/image and borders
# image - adds image
# compound - is supposed to allow to combine both text and images but I cant seem to get it to work

label.pack() # - actually adds it onto the window (to a by default location unless otherwise specified)
# label.place(x=100, y=100) # places the label at a specific coordinate on the GUI

window.mainloop()