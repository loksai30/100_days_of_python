from turtle import Turtle

class Score(Turtle):
    score=-1
    def __init__(self):
        self.high_score=0
        super().__init__()
        self.goto(0,280)
        self.score_board()
        self.hideturtle()
    def game_over(self):
        self.clear()
        if self.high_score<self.score:
            self.high_score=self.score
        self.score=0
        # self.write(f"Your Score : {self.score}", align="center", font=("Arial", 15,"normal"))
        # self.write(f"Highest score: {self.high_score}", align="center", font=("Arial", 15,"normal"))
        self.penup()
        # self.goto(0,0)
        self.pendown()


    def score_board(self):
        self.clear()
        self.score+=1
        self.pencolor("white")
        self.write(f"Your Score : {self.score} Highest score: {self.high_score}", align="center", font=("Arial", 15,"normal"))
        # self.write(f"Highest score: {self.high_score}", align="center", font=("Arial", 15,"normal"))

    # def game_over(self):
