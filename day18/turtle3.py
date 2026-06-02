from turtle import Turtle,Screen
import random
tim=Turtle()
tim.shape("turtle")
tim.speed(0)
lis=["red","blue","green","yellow","purple","pink","brown","orange","pink","violet"]
for i in range(120):
    tim.right(3)
    tim.circle(100)
    tim.color(random.choice(lis))




screen = Screen()
screen.exitonclick()