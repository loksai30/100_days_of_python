import tkinter
window=tkinter.Tk()
window.title("My first GUI program")
window.minsize(400,400)
my_label=tkinter.Label(text="I am label")#font=(default arguments)
my_label.pack(side="left")
window.mainloop()


