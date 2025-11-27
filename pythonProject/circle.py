from turtle import Turtle, Screen
import random
t = Turtle()
colors = ["white", "black", "red", "green", "blue", "cyan", "magenta", "yellow", "orange", "purple", "brown", "gray"]

for _ in range(100):
  t.color(random.choice(colors))
  t.circle(100)
  t.right(10)
  t.speed(100)










screen = Screen()
screen.exitonclick()