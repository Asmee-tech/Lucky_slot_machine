from tkinter import *
import random
from tkinter import messagebox

screen=Tk()
screen.title("Lucky Slots")
screen.geometry("300x400")

def spin():
    l1=random.randint(0,9)
    l2=random.randint(0,9)
    l3=random.randint(0,9)
    
    lab1.config(text=str(l1))
    lab2.config(text=str(l2))
    lab3.config(text=str(l3))
    
    if l1==l2==l3:
        messagebox.showinfo("Jackpot","Jackpot! You win €1000!")
    elif l1==l2 or l1==l3 or l2==l3:
        messagebox.showinfo("Mini prize","Mini prize! You win €10!")
    else:
        messagebox.showinfo("Bad luck","Bad luck try again")

lab1=Label(screen,text="0",font=("merriweather", 30))
lab2=Label(screen,text="0",font=("merriweather", 30))
lab3=Label(screen,text="0",font=("merriweather", 30))
spin=Button(screen,text="SPIN",command=spin)

lab1.grid(row=0,column=0)
lab2.grid(row=0,column=1)
lab3.grid(row=0,column=2)
spin.grid(row=1,column=1)
screen.mainloop()