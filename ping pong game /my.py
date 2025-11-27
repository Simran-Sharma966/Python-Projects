from turtle import *

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.tim_score = 0
        self.tur_score = 0
        self.update_score()


    def update_score(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.tim_score, align="center", font=("Courier", 80, "normal"))
        self.goto(100, 200)
        self.write(self.tur_score, align="Center", font=("Courier", 80, "normal"))


    def tim_point(self):
        self.tim_score += 1
        self.update_score()

    def tur_point(self):
        self.tur_score += 1
        self.update_score()





