from tkinter import Tk, PhotoImage
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
try:
    data = pandas.read_csv('learn_language.csv')
except FileNotFoundError:
    data = pandas.read_csv('language.csv')

to_learn = data.to_dict(orient='records')
print(to_learn)
current_card={}

def next_card():
    global current_card,flip
    window.after_cancel(flip)
    current_card=random.choice(to_learn)
    print(current_card['Hindi'])
    canvas.itemconfig(card_text,text=current_card['Hindi'],fill='black')
    canvas.itemconfig(card_title,text="Hindi",fill='black')
    canvas.itemconfig(canvas_back,image=card_fronth,)
    flip = window.after(3000, flip_card)
def flip_card():
    canvas.itemconfig(card_title,text="English",fill='white')
    canvas.itemconfig(card_text,text=current_card['English'],fill='white')
    canvas.itemconfig(canvas_back,image=card_back)
def is_known():
    to_learn.remove(current_card)
    next_card()
    pandas.DataFrame(to_learn).to_csv('learn_language.csv',index=False)

from tkinter import *
window = Tk()
window.title("flash card")
window.config(bg=BACKGROUND_COLOR,padx=50,pady=50)

flip=window.after(3000,flip_card)

canvas=Canvas(width=800,height=530,bg=BACKGROUND_COLOR,highlightthickness=0)

card_back=PhotoImage(file='images/card_back.png')
card_fronth=PhotoImage(file="images/card_front.png")
canvas_back=canvas.create_image(400,260,image=card_fronth,)
card_title=canvas.create_text(400,150,text="Title",font=("Ariel",40,"bold"),fill='black')
card_text=canvas.create_text(400,260,text="word",font=("Ariel",40,"bold"),fill='black')

canvas.grid(column=0,row=0)

image=PhotoImage(file="images/wrong.png")
print(image)
unknown=Button(image=image,highlightthickness=0,command=next_card)
unknown.grid(column=0,row=1)

image2=PhotoImage(file="images/right.png")
print(image)
known=Button(image=image2,highlightthickness=0,command=is_known)
known.grid(column=1,row=1)
next_card()

window.mainloop()
