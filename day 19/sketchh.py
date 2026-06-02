import turtle
from turtle import Turtle,Screen

tim=Turtle()
screen=Screen()
# tim.circle(100,10)


def fun():
    tim.forward(20)
def fun2():
    tim.backward(20)
def fun3():
    tim.reset()
def fun4():
    tim.setheading(tim.heading()+10)
    # tim.circle(100, 10)
def fun5():
    tim.circle(-100, 10)

screen.listen()


screen.onkeypress(fun,"W")
screen.onkeypress(fun2, "S")
screen.onkeypress(fun3, "C")
screen.onkeypress(fun4, "A")
screen.onkeypress(fun5, "D")

screen.exitonclick()



