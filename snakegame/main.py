import time
from turtle import *
screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("my snake name")
screen.tracer(0)
all_positions = [(0, 0), (-20, 0), (-40, 0)]
segment = []

for position in range(3):
    new_segment = Turtle("square")
    new_segment.color("white")
    new_segment.penup()
    new_segment.goto(all_positions[position])
    segment.append(new_segment)


game_is_on = True
while game_is_on:
     screen.update()
     time.sleep(0.1)

     for seg_num in range( len(segment) - 1, 0, -1):
         new_x = segment[seg_num - 1].xcor()

         new_y = segment[seg_num - 1].ycor()

         segment[seg_num].goto(new_x,new_y)
     segment[0].forward(20)
     segment[0].left(90)
















screen.exitonclick()