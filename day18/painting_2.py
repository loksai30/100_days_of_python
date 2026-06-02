import turtle

from colorgram import colorgram
from turtle import Turtle,Screen
import random

turtle.colormode(255)
tim=Turtle()
tim.hideturtle()
screen=Screen()
lis=[]
# tim.xcor()

# tim.setheading(225)
# tim.forward(300)
# tim.setheading(0)
tim.penup()

tim.setx(-230)
tim.sety(-250)
tim.pendown()
colors=colorgram.extract('imagee.jpg',15)
print(colors)
for i in range(15):
    lis.append((colors[i].rgb[0], colors[i].rgb[1], colors[i].rgb[2]))

for j in range(10):
    for i in range(10):
        tim.dot(20,(lis[random.randint(0,14)]))
        tim.penup()
        tim.forward(50)

    tim.setheading(90)
    tim.forward(50)
    tim.setheading(180)
    tim.forward(500)
    tim.setheading(0)
tim.hideturtle()





screen.exitonclick()