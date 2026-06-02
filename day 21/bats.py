from turtle import Turtle,Screen

class Bats(Turtle):
    def __init__(self):
        super().__init__()
        self.backward(440)
        self.color("white")
        self.shape("square")
        self.setheading(90)
        self.shapesize(stretch_wid=0.7, stretch_len=3)

    def up(self):
            print("hi")
            self.forward(40)
            self.a=True
            # screen.update()

    def down(self):
            self.backward(40)
            self.a=True
