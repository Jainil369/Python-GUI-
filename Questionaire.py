from tkinter import *

window = Tk()
window.geometry("400x400")

def answer(answer):
    if answer == 26:
        decision.configure(text = "Wrong")
    elif answer == 39:
        decision.configure(text = "Correct")
    elif answer == 36:
        decision.configure(text = "Wrong") 


title = Label(window,text = "Game")
title.place(x = 180,y=10)
Q1 = Label(window,text = "1)What is 13 x 3")
Q1.place(x=30,y=40)
A1 = Button(window,text = "26",command = lambda x = 26:answer(x))
A2 = Button(window,text = "39",command = lambda x = 39:answer(x))
A3 = Button(window,text = "36",command = lambda x = 36:answer(x))
A1.place(x=40,y=60)
A2.place(x=40,y=90)
A3.place(x=40,y=120)
decision = Label(window ,text = "")
decision.place(x=80,y=160)
window.mainloop()