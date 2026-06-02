from tkinter import *
window=Tk()
window.minsize(300,100)
window.title("Mile to Km converter")
# window.pack()
def change():
    label.config(text=round(1.61*int(entry.get()),2))

list=['       ',"Miles","is equal to","Km",]
button=Button(width=10,text="calculate",command=change)
button.grid(row=2,column=1)

my_label=Label(text=list[0])
my_label.grid(row=0,column=0)

my_label=Label(text=list[1])
my_label.grid(row=0,column=2)

my_label=Label(text=list[2])
my_label.grid(row=1,column=0)

my_label=Label(text=list[3])
my_label.grid(row=1,column=2)

label = Label(text=0)
label.grid(row=1, column=1)




entry=Entry(width=10,)
entry.insert(END, string="           0",)

entry.grid(row=0,column=1)



window.mainloop()