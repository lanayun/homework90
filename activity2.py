import tkinter
from tkinter import *
from datetime import date

root = Tk()

root.title('date-name')
root.geometry('600x400')

hi = Label(text = "input 2 numbers",fg="white",bg="#666666",height=1,width=300)
name = Entry()
name_entry = Entry()

def display():
    name2 = name.get()
    name1 = name_entry.get()
    global Message
    message = " is the summery" 
    greet = int(name1)+int(name2)

    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,)

text_box = Text(height=3)
btn = Button(text="begin",command=display,height=1,bg="#010101",fg='white')

hi.pack()
name.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()

