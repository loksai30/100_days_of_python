import turtle

from colorgram import colorgram
from turtle import Turtle,Screen
import random

turtle.colormode(255)
tim=Turtle()
colors=colorgram.extract('imagee.jpg',15)
lis=[]
for i in range(15):
    color=(colors[i].rgb[0],colors[i].rgb[1],colors[i].rgb[2])
    lis.append(color)
tim.penup()
tim.setx(-230)
tim.sety(-250)
# turtle.teleport(-300,-250)
print(lis[6])
# tim.color(lis[6])
angle=0
for i in range(10):
    for j in range(10):
        tim.pendown()
        tim.dot(20, lis[j])
        tim.penup()
        tim.forward(50)
    tim.dot(20, lis[j])

    # if i%2==0:
    tim.setheading(90)
    # tim.left(90)
    angle=angle+180
    tim.forward(70)
    tim.setheading(angle)
     # tim.left(90)
    # else :
    #     tim.right(90)
    #     tim.forward(70)
    #     tim.right(90)
    # tim.pendown()
    # tim.dot(20, lis[i])
    # tim.forward(50)


screen=Screen()
screen.exitonclick()