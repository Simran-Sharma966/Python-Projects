import turtle
import pandas
from turtle import *
df = pandas.read_csv("50_states.csv")
print(df)
screen = Screen()
screen.title("US state games ")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
all = df.state.to_list()
print(all)
_state = screen.textinput(title = "Guess the State ", prompt="input another text")
print(_state)
if _state in  all:
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    d = df[df.state == _state]
    t.goto(int(d.x) , int(d.y))
    t.write(_state)





screen.exitonclick()