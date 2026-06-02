from turtle import Turtle,Screen
from paddle import *
from ball import *
import time
from scoore import *

screen=Screen()
screen.tracer(0)
screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")

paddle=Paddle()
ball=Ball()
pad_com=Paddle()
score=Score()

paddle.goto(370,0)
pad_com.goto(-370,0)
screen.listen()
screen.onkey(paddle.go_up,"Up")
screen.onkey(paddle.go_down,"Down")
screen.onkey(pad_com.go_up,"w")
screen.onkey(pad_com.go_down,"s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    # ball.xmove can be changed or this ball.move_speed which is changed 0.9 times

    screen.update()
    ball.move()
    if ball.ycor()>280 or ball.ycor()<-280:
        print("You Win!")
        ball.bounce_y()
    if ball.distance(paddle)<50 and ball.xcor() > 350 or ball.distance(pad_com)<50 and ball.xcor() < -350:
        # print("You Lose!")
        ball.bounce_x()
        ball.ymove=ball.xmove=ball.ymove*1.1
    if ball.xcor()>390 :
        ball.reset_position()
        score.l_score += 1
        score.writ()

    if ball.xcor()<-390 :
        ball.reset_position()
        score.r_score += 1
        score.writ()
screen.exitonclick()

