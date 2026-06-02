from turtle import Turtle,Screen
timmy =Turtle()
timmy.shape("turtle")
lis=["red", "blue", "black", "green", "purple","pink","violet"]

for i in range(3,10):
    timmy.color(lis[i - 3])
    for j in range(i):
        timmy.forward(70)
        timmy.right(360/i)


screen = Screen()
screen.exitonclick()
