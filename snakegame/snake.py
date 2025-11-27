class Snake:
    def __init__(self):
       for position in range(3):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(all_positions[position])
        segment.append(new_segment)