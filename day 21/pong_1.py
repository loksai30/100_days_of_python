from turtle import Screen
from score import Score
from bats import Bats
from ball import *
screen = Screen()
screen.tracer(0)
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=900, height=600)
# screen.tracer(0)
scoreboard = Score()
ball=Ball()
bats= Bats()
screen.update()
screen.listen()

screen.tracer(1)
screen.onkey(bats.up, "Up")
screen.onkey(bats.down, "Down")
ball.move()
while True:
    if ball.ycor()>280 or ball.ycor()<-280:
        print("You Win!")
        ball.bounce()
    if (-30<ball.ycor()-bats.ycor() < 30 and ball.xcor()<-400) or ball.xcor()>440:
        ball.move()
        ball.forward(20)
        screen.update()

        print("hi")

    else:
        screen.update()
        time.sleep(0.08)

    ball.forward(20)
    screen.update()

screen.exitonclick()