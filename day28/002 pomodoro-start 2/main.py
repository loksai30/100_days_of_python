from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
lis=[1,2,3,4,5,6,7,8,9,10,11,12,13]
reps=0
timer=None

# ---------------------------- TIMER RESET ------------------------------- #
def reset():
    global reps
    reps=0
    # window.after_cancel(timer)
    canvas.itemconfig(text,text="00:00")
    label.config(text="")
    input.config(text="TIMER",fg=GREEN,bg=YELLOW,)

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start():
    global reps
    reps += 1
    if reps%8==0:
        countdown(LONG_BREAK_MIN*60)
        input.config(text="BREAK",fg=GREEN)

    elif reps%2!=0:
        countdown(WORK_MIN*60)
        input.config(text="WORK",fg=PINK)


    else:
        countdown(SHORT_BREAK_MIN*60)
        input.config(text="BREAK",fg=RED)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #


def countdown(count):
    minutes=int(count/60)
    if count%60<10:
        canvas.itemconfig(text, text=f"{minutes}:0{count % 60}")
    else:
        canvas.itemconfig(text,text=f"{minutes}:{count%60}")
    if count>0:
        global timer
        timer=window.after(1000,countdown,count-1)
        print(timer)
    else:
        start()
        mark=''
        for i in range(0,int(reps/2)):
            mark+=check
        label.config(text=mark)

# ---------------------------- UI SETUP ------------------------------- #

def say_something():
    print("hi")
window=Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50,bg=YELLOW)

canvas=Canvas(width=200, height=244,bg=YELLOW,highlightthickness=0)
check="☑️"
pink=PhotoImage(file='tomato.png')
canvas.create_image(100,122,image=pink)
text=canvas.create_text(100,130,text="00:00",font=(FONT_NAME,35,"bold"),fill=GREEN)
canvas.grid(column=1,row=1)

button=Button(text="Start",highlightthickness=0,highlightbackground=YELLOW,command=start)
button.grid(column=0,row=2)

button1=Button(text="Reset",highlightthickness=0,highlightbackground=YELLOW,command=reset)
button1.grid(column=2,row=2)

input=Label(text='TIMER',fg=GREEN,bg=YELLOW,font=(FONT_NAME,35,"bold"))
input.grid(column=1,row=0)

label=Label(bg=YELLOW,fg=RED)
label.grid(column=1,row=3)

window.mainloop()