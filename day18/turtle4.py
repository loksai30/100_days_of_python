
# from turtle import Turtle,Screen
# import random
# tim=Turtle()
# tim.shape("turtle")
# tim.pensize(7)
# tim.speed(0)
# lis=[90,180,270,360]
# colour=["red","blue","green","yellow","purple","pink","brown","orange","pink","violet"]
#
# for i in range(100):
#     direction=random.choice(lis)
#     tim.color(random.choice(colour))
#     tim.left(direction)
#     tim.forward(40)
#
#
# screen = Screen()
# screen.exitonclick()

import turtle
from turtle import Turtle,Screen
import random
# def random_colour:

turtle.colormode(255)
tim=Turtle()
tim.shape("turtle")
tim.pensize(7)
tim.speed(0)
lis=[90,180,270,360]

for i in range(100):
    direction=random.choice(lis)
    tim.color((random.randint(0,255),random.randint(0,255),random.randint(0,255)))
    tim.left(direction)
    tim.forward(40)


screen = Screen()
screen.exitonclick()