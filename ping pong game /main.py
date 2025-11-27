import time
from turtle import *
from ball import Ball
from my import Scoreboard
screen = Screen()
screen.bgcolor("black")
screen.setup(800, 600)
screen.title("pong game ")
screen.tracer(0)

tim = Turtle()
tim.color("white")
tim.shape("square")
tim.shapesize(5, 1)
tim.penup()
tim.goto(355,0)
def go_up():
    new_y = tim.ycor() + 20
    tim.goto(tim.xcor(), new_y)
def go_down():
    new_y = tim.ycor() - 20
    tim.goto(tim.xcor(), new_y)

tur = Turtle()
tur.color("white")
tur.shape("square")
tur.shapesize(5, 1)
tur.penup()
tur.goto(-355, 0)

def go_up1():
    new_y = tur.ycor() + 20
    tur.goto(tur.xcor(), new_y)

def go_down1():
    new_y = tur.ycor() - 20
    tur.goto(tur.xcor(), new_y)
ball = Ball()
score = Scoreboard()

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_up1, "w")
screen.onkey(go_down1, "s")


gameon = True
while gameon:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(tim) < 50 and ball.xcor() > 340 or ball.distance(tur) < 50 and ball.xcor() < -340:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset_position()
        score.tim_point()



    if ball.xcor() < -380:
        ball.reset_position()
        score.tur_point()














screen.exitonclick()