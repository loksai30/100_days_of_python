from turtle import Turtle
import time
import random
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.color("white")
        self.penup()
    def move(self):
        if 90 > self.heading() > -90:
            self.setheading(random.randint(150, 210))
            print("lok")
        # self.setheading(180-self.heading())
        else:
            print("hello")
            self.setheading(random.randint(-30,30))
    def bounce(self):
        print("bouncing")
        self.setheading(180 - self.heading())
    def move_forward(self):
        self.forward(30)