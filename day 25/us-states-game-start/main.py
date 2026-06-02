from turtle import Screen
import turtle
screen=Screen()
screen.title("U.S states guessing game")
screen.addshape("blank_states_img.gif")
# turtl
import pandas
data=pandas.read_csv('50_states.csv')
print(data)
dataa=data.state.to_list()
print(dataa)

turtle.shape("blank_states_img.gif")
correct=True
guess_states=[]
while len(guess_states)<50 and correct:
    guess=screen.textinput(f"{len(guess_states)}/50 states are guessed","whats another states in image? ").title()


    if guess in dataa:
        guess_states.append(guess)
        tim=turtle.Turtle()
        tim.hideturtle()
        tim.penup()
        p=data[data.state == guess]
        tim.goto(int(p.x),int(p.y))
        tim.write(guess)
    if guess=="Quit":
        correct=False
lis={"state":[]}
for state in dataa:
    if state not in guess_states:
        lis["state"].append(state)

pandas.DataFrame(lis).to_csv('50_state.csv')

# screen.mainloop()
