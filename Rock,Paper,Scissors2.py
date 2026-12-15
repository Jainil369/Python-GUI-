from tkinter import *
import random
import tkinter.font as font

window = Tk()
window.geometry("600x400")
window.configure(bg = "light blue")
score = 0
scores = Label(window,text = "Your score is " + str(score))
scores.place(x=330,y=160)
computer_score = 0
computer_scores = Label(window,text = "Computer score is " + str(computer_score))
computer_scores.place(x=330,y=200)
choices = ["Rock","Paper","Scissors"]

def decision(choice):
    global computer_score,score
    computer_choice = random.choice(choices)
    Computer.config(text = "Computer has picked " + computer_choice)
    your.config(text = "You have picked " + choice)
    if choice ==  computer_choice :
        answer.config(text = "It is a tie")
    elif choice == "Rock" and computer_choice == "Paper":
        answer.config(text = "Computer has won")
        computer_score += 1
        computer_scores.config(text = "Computer score is " + str(computer_score))
    elif choice == "Rock" and computer_choice == "Scissors":
        answer.config(text = "You have won ")
        score += 1
        scores.config(text = "Your score is " + str(score))
    elif choice == "Paper" and computer_choice == "Rock":
        answer.config(text = "You have won")
        score += 1 
        scores.config(text = "Your score is " + str(score))
    elif choice == "Paper" and computer_choice == "Scissors":
        answer.config(text = "Computer has won")
        computer_score += 1
        computer_scores.config(text = "Computer score is " + str(computer_score))
    elif choice == "Scissors" and computer_choice == "Rock":
        answer.config(text= "Computer has won")
        computer_score += 1
        computer_scores.config(text = "Computer score is " + str(computer_score))
    elif choice == "Scissors" and computer_choice == "Paper":
        answer.config(text = "You have won")
        score += 1
        scores.config(text = "Your score is " + str(score))

Rock = Button(window,text = "Rock",width = 6,command = lambda x = "Rock":decision(x))
Paper = Button(window,text = "Paper",width = 6,command = lambda x = "Paper":decision(x) )
Scissors = Button(window,text = "Scissors",width = 6,command = lambda x = "Scissors":decision(x))
Computer = Label(window,text = "",width = 30,bg = "light blue")
Title = Label(window,text = "Rock,Paper,Scissors",font = font.Font(size = 30),bg= "light blue" )
Options = Label(window,text = "Your options",font = font.Font(size = 10),fg = "grey",bg = "light blue")
answer = Label(window,text = "",width = 18)
your = Label(window,text = "",width = 30,bg = "light blue")

Rock.place(x=150,y=100)
Paper.place(x=225,y=100)
Scissors.place(x=300,y=100)
Title.place(x=100,y=25)
Options.place(x=50,y=100)
Computer.place(x=100,y=150)
answer.place(x=125,y=220)
your.place(x=125,y=180)

window.mainloop()