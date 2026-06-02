import time
from turtle import Screen
from player import Player
from car_manager import *
from score_board import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player=Player()
screen.listen()
cars=CarManager()
scoreboard=Scoreboard()

screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    cars.obj()
    cars.car_move()
    for car in cars.lis:
        if player.distance(car) < 20:
            print("You lost")
            scoreboard.game_over()
            screen.update()
            game_is_on = False
    if player.ycor() > 290:
        player.goto(0,-280)
        cars.levelup()
        scoreboard.level_count()

screen.exitonclick()