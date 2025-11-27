from turtle import Turtle, Screen
import random
t = Turtle()



direction = [0,90,180,30,270]

for _ in range(200):
    t.forward(20)
    t.width(10)
    t.setheading(random.choice(direction))







screen = Screen()
screen.exitonclick()