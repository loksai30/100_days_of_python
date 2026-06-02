from tkinter import *

window=Tk()
window.title("my window")
# window.colo("black")
window.minsize(600,400)
# window.config(bg='#fff')

my_label=Label(text="This is my label")
my_label.pack()


def button_clicked():
    my_label.config(text="button clicked")
    print(input.get())

button=Button(text="my button",width=10,command=button_clicked)
# button.width(10)
button.pack()
# button.config(padx=20,pady=20)


input=Entry(width=10)
input.pack()
print(input.get())

# button.place(xcor,ycor)
# button.grid(0,0)(1,0) window is divided into a grid

window.mainloop()
