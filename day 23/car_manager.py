import random
from turtle import Turtle
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
a=0


class CarManager(Turtle):
    lis=[]
    STARTING_MOVE_DISTANCE = 5
    def __init__(self):
        super().__init__()
        self.hideturtle()

    def obj(self):
        i=random.randint(0,5)
        if i==1:
            new_car=Turtle()
            new_car.shape("square")
            new_car.color(random.choice(COLORS))
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.goto(300, random.randint(-250, 250))
            self.lis.append(new_car)
    def car_move(self):
        for car in self.lis:
            car.backward(self.STARTING_MOVE_DISTANCE)


    def levelup(self):
         self.STARTING_MOVE_DISTANCE += MOVE_INCREMENT