from turtle import Turtle, Screen


t = Turtle()
sides = 3
def shape(sides):
  angle = 360 / sides
  for _ in range(sides):
    t.forward(100)
    t.right(angle)
    sides += 1


for n in range(3,11):
    shape(n)






screen = Screen()
screen.exitonclick()