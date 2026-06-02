from turtle import Turtle
import numpy as np

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.color("white")
        self.penup()
        self.xmove=10
        self.ymove=10

    def move(self):
        new_x= self.xcor() + self.xmove
        new_y=self.ycor()+self.ymove
        self.goto(new_x,new_y )

    def bounce_y(self):
        print("bouncing")
        # self.xmove=-self.xmove
        self.ymove=-self.ymove
        # new_y = self.ycor() + self.ymove
        # new_x = self.xcor() + self.xmove
        # new_x = self.xcor() + 10*np.sign(self.xcor())
        # new_y = self.ycor() + 10*np.sign(self.ycor())
        # new_y = self.ycor() +10

    def bounce_x(self):
        print("bouncing")
        # self.xmove=-self.xmove
        self.xmove = -self.xmove
        # new_y = self.ycor() + self.ymove
        # new_x = self.xcor() + self.xmove

    def reset_position(self):
        self.goto(0,0)
        # self.setheading(180)
        self.bounce_x()
        self.xmove=10
        self.ymove=10

