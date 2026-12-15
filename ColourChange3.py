from tkinter import *

window = Tk()
window.geometry("400x400")

def change(color):
    if color == "red":
        window.configure(bg = "red")
    elif color == "blue":
        window.configure(bg = "blue")
    elif color == "green":
        window.configure(bg = "green")

title = Label(window,text = "Colour change")
title.place(x=90,y=10)
red = Button(window,text = "Red",command = lambda x = "red":change(x))
red.place(x=50,y=50)
blue = Button(window,text = "Blue",command = lambda x = "blue":change(x))
blue.place(x=90,y=50)
green = Button(window,text = "Green",command = lambda x = "green":change(x))
green.place(x=50,y=80)



window.mainloop()