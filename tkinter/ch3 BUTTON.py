from tkinter import *
count=0
def cc():
    print("Button Clicked")




def cc():
    
    global count
    count+=1
    print(count)


w=Tk()
photo=PhotoImage(file="D:\\sudar cal.py\\logo imp.png")


w.geometry("800x600")
w.title("button")
w.config(bg="black")

bt=Button(w,
          text="CLICK ME",
          command=cc,
          font=("comic sans",20),
          fg="#00ff00",
          bg="black",
          activeforeground="#00ff00",
          activebackground="black",
          state=ACTIVE,                #active,disabled
          image=photo,
          compound="top").pack()





w.mainloop()
