import random
from turtle import Turtle,Screen
lis=[]
yaxis=[-70,-40,-10,20,50,80]
colour=["red","green","blue","yellow","violet","orange"]
screen=Screen()
screen.setup(500,400)
user_input=screen.textinput("Make a bet","which turtle will win thw race? choose a color")
for i in range(6):
    tim=Turtle()
    tim.shape("turtle")
    tim.color(colour[i])
    tim.penup()
    tim.goto(-230,yaxis[i])
    lis.append(tim)

race_is_on=True
# if user_input:
#     race_is_on=True
while race_is_on:
    i=0
    for timmy in lis:
        i=i+1
        timmy.forward(random.randint(0,10))
        if timmy.xcor()>230:
            race_is_on=False
            winner=i

if colour[winner].lower()==user_input.lower():
    print("You won!")
else:
    print("You lost!")




screen.exitonclick()

