from turtle import Turtle,Screen
# from r import*
from day24_score import Score
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.speed("fastest")
        self.initial()

    def initial(self):
        self.shape("circle")
        self.shapesize(0.5,0.5)
        self.penup()
        self.color("red")
        self.position()

    def position(self):
        self.goto(random.randint(-280,280),random.randint(-280,280))