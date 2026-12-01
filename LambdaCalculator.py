from tkinter import *

window = Tk()
window.geometry("400x400")
num1 = ""
num2 = ""
operator = ""
total = 0

def put(num):
    global operator
    global num1,num2,total
    if num == "=":
        if operator == "+":
            total = int(num1) + int(num2)
        elif operator == "-":
            total = int(num1)-int(num2)
        elif operator == "x":
            total = int(num1) * int(num2)
        elif operator == "/":
            total = int(num1)/int(num2)
        panel.configure(text = panel.cget("text") + "=" + str(total))
    elif num in ["+","-","/","x"]:
        operator = num
        panel.configure(text = panel.cget("text") + str(operator))
    elif operator == "":
        num1 += str(num)
        panel.configure(text = str(num1))
    elif operator != "":
        num2 += str(num)
        panel.configure(text = panel.cget("text") + str(num))
    
def clears():
    global num1,num2,total,operator
    panel.configure(text ="")
    num1 = ""
    num2 = ""
    total = 0
    operator = ""

title = Label(window,text = "Calculator")
title.place(x=150,y=5)
panel = Label(window,text = "")
panel.place(x=150,y=40)
one = Button(window,text = "1",command = lambda x = 1:put(x))
one.place(x=130,y=70)
two = Button(window,text = "2",command = lambda x = 2:put(x))
two.place(x=160,y=70)
three = Button(window,text = "3",command = lambda x = 3:put(x))
three.place(x=190,y=70)
four = Button(window,text = "4",command = lambda x = 4:put(x))
four.place(x=130,y=100)
five = Button(window,text = "5",command = lambda x = 5:put(x))
five.place(x=160,y=100)
six = Button(window,text = "6",command = lambda x = 6:put(x))
six.place(x=190,y=100)
seven = Button(window,text = "7",command = lambda x = 7:put(x))
seven.place(x=130,y=130)
eight = Button(window,text = "8",command = lambda x = 8:put(x))
eight.place(x=160,y=130)
nine = Button(window,text = "9",command = lambda x = 9:put(x))
nine.place(x=190,y=130)
zero = Button(window,text = "0",command = lambda x = 0:put(x))
zero.place(x=160,y=160)
plus = Button(window,text = "+",command = lambda x = "+":put(x))
plus.place(x=230,y=70)
minus = Button(window,text = "-",command = lambda x = "-":put(x))
minus.place(x=230,y=100)
multiply = Button(window,text = "x",command = lambda x = "x":put(x))
multiply.place(x=230,y=130)
divide = Button(window,text = "/",command = lambda x = "/":put(x))
divide.place(x=230,y=160)
submit = Button(window,text = "=",command = lambda x = "=":put(x))
submit.place(x = 130,y=160)
clear = Button(window,text = "C",command = clears)
clear.place(x=190,y=160)

window.mainloop()
