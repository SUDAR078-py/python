from tkinter import *

def s():
    u=e1.get()
    print("hello",u) 
    e1.config(state=DISABLED)

def d():
    e1.delete(0,END)

def b():
    e1.delete(len(e1.get())-1,END)

w=Tk()


e1=Entry(w,font=("arial",10,"bold"),
         fg="#00ff00",
         bg="black",
         show="*")
e1.insert(1,"")                               #entry.insert(0.'Spongebob')
                                              #entry.config(show="*")
                                              #entry.config(state=DISABLED) 
e1.pack(side=LEFT)

bt=Button(w, text="Submit", command=s)
bt.pack(side=RIGHT)

bt_del=Button(w, text="delete", command=d)
bt_del.pack(side=RIGHT)


bt_BK=Button(w, text="backspace", command=b)
bt_BK.pack(side=RIGHT)

w.mainloop()




