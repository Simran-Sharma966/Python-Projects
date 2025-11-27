from turtle import Turtle, Screen
import random
t = Turtle()
colors = ["white", "black", "red", "green", "blue", "cyan", "magenta", "yellow", "orange", "purple", "brown", "gray"]

for _ in range(100):
  t.color(random.choice(colors))
  t.dot(20)
  t.pendown()
  t.forward(100)
  t.penup()
  t.speed(50)










screen = Screen()
screen.exitonclick()