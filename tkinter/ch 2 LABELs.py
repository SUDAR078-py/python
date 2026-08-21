from tkinter import *

w=Tk()

photo=PhotoImage(file="D:\\sudar cal.py\\logo imp.png")

w.geometry("800x600")
w.title("LABEL")
w.config(bg="black")


lb=Label(w,
         text="hi every one",
         font=("arial",40,"bold"),
         fg="#00FF00",
         bg="black",
         relief="sunken", #groove,flat,solid,raised,sunken
         bd=10,
         padx=10,
         pady=10,
         image=photo,
         compound="top").pack()  #top,bottom,left,right,center
#lb.place(x=...,y=...)




w.mainloop()