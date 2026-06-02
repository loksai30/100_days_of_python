import time
from turtle import Turtle,Screen
from snake import Snake
from food import Food
from score import Score
# def fun():
#     tim.right(90)
screen = Screen()
screen.setup(600,600)
screen.textinput("start","do you want to start?")
screen.bgcolor("black")
screen.listen()
screen.bgcolor("black")
screen.title("My snake game")
screen.tracer(0)
# print(turtle.getshapes())
# lis=[]
# coordinates=[(0,0),(20,0),(40,0)]
# # coordinate_x
# for i in range(0,3):
#     tim = Turtle()
#     tim.shape("square")
#     tim.color("white")
#     tim.penup()
#     tim.goto(coordinates[i])
#     lis.append(tim)

snake=Snake()
food=Food()
score=Score()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on=True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    snake.move()
    if snake.lis[-1].distance(food)<20:
        food.position()
        score.score_board()
        snake.add()
    if snake.lis[-1].xcor()>280 or snake.lis[-1].xcor()<-280 or snake.lis[-1].ycor()>280 or snake.lis[-1].ycor()<-280:
        # time.sleep(5)
        game_is_on=False
        score.game_over()

    for snae in snake.lis:
        if snae==snake.lis[-1]:
            pass
        elif snake.lis[-1].distance(snae)<10:
            game_is_on=False
            # print(snae)
            # for i in range(len(snake.lis)):
            #     if snake.lis[i]==snae:
            #         print (i)
            score.game_over()




    # for i in range(0,2):
    #     coordinate_x=lis[i+1].xcor()
    #     coordinate_y=lis[i+1].ycor()
    #     lis[i].goto(coordinate_x,coordinate_y)
    # lis[2].forward(20)
        # time.sleep(1)
        # lis[i].right(90)



# lis[0].setheading(90)
# while True:
#     for li in lis:
#         li.forward(5)
#         screen.onkey(fun,"w")


screen.exitonclick()