import time
from turtle import Turtle,Screen

class Snake(Turtle):
    coordinates = [(0, 0), (20, 0), (40, 0)]
    lis = []
    # tim
    i=0
    def __init__(self):
        super().__init__()

        # coordinate_x
        for i in range(0, 3):
            self.init(self.coordinates[i])

    def init(self,coordinates):
        self.i+=1
        tim = Turtle()
        tim.shape("square")
        tim.color("white")
        tim.penup()
        tim.goto(coordinates)
        if self.i <4:
            self.lis.append(tim)
        else:
            self.lis.insert(0,tim)

    def add(self):
        self.init(self.lis[0].position())

        # self.lis[0]=b
        # time.sleep(0.5)
    def clearr(self):
        for i in range(0, len(self.lis)-3):
            self.lis.remove(self.lis[i])
        self .goto(0,0)


    def move(self):

        self.a=len(self.lis) - 1
        print(self.a)
        for i in range(0, self.a):
            coordinate_x = self.lis[i + 1].xcor()
            coordinate_y = self.lis[i + 1].ycor()
            self.lis[i].goto(coordinate_x, coordinate_y)
        # time.sleep(0.1)
        self.lis[self.a].forward(20)

    def up(self):
        if self.lis[self.a].heading()!=270:
            self.lis[self.a].setheading(90)
    def down(self):
        if self.lis[self.a].heading()!=90:
            self.lis[self.a].setheading(270)
    def left(self):
        if self.lis[self.a].heading()!=0:
            self.lis[self.a].setheading(180)
    def right(self):
        if self.lis[self.a].heading()!=180:
            self.lis[self.a].setheading(0)