import turtle
from turtle import Turtle,Screen

tim=Turtle()
screen=Screen()

def fun():
    tim.forward(20)

screen.listen()
screen.onkeypress(fun,"a")




screen = Screen()
screen.exitonclick()
