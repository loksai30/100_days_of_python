from turtle import Turtle

class Score(Turtle):
    score=-1
    def __init__(self):
        super().__init__()
        self.goto(0,280)
        self.score_board()
    def game_over(self):
        self.penup()
        self.goto(0,0)
        self.pendown()
        self.write("GAME OVER", align="center", font=("Arial", 24, "bold"))

    def score_board(self):
        self.clear()
        self.score+=1
        self.pencolor("white")
        self.write(f"Your Score : {self.score}", align="center", font=("Arial", 15,"normal"))