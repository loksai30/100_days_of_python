from turtle import *

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.speed(0)
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=4, stretch_len=1)
        self.penup()

    def go_up(self):
        # paddle.ycor()+20
        self.goto(self.xcor() , self.ycor() + 40)

    def go_down(self):
        self.goto( self.xcor(),self.ycor() - 40)