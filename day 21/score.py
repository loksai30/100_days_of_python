from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.goto(0, -280)
        self.pencolor("white")
        self.setheading(90)
        self.dotted()
        self.score = 0
        self.writ()

    def writ(self):
        self.goto(-100,230)
        self.color("white")
        self.pensize(7)
        self.write(0, align="center", font=("orbitron", 70, "bold"))
        self.goto(100,230)
        self.write(0, align="center", font=("orbitron", 70, "bold"))
    def dotted(self):
        for i in range(15):
            self.forward(20)
            self.penup()
            self.forward(20)
            self.pendown()
        self.penup()




