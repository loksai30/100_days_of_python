from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    level=0
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.level_count()

    def level_count(self):
        self.goto(-280,260)
        self.level+=1
        self.clear()
        self.write(f"Current level: {self.level}", align="left", font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=FONT)

