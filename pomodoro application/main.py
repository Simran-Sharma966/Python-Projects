from tkinter import *
import math

PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 0.3
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timing = NONE

#----------------setting up the window ---------------------------------------

window = Tk()
window.config(padx = 100 ,pady = 100,bg = YELLOW)
window.title("Pomodoro Application")


#----------------activating the count down  button ---------------------------------------
def count_down(count):

    cur_min = math.floor(count/60)
    cur_sec = count % 60
    if cur_sec == 0 :
        cur_sec = "00"
    elif cur_sec <= 9:
        cur_sec = f"0{cur_sec}"
    canvas.itemconfig(image_text , text = f"{cur_min}:{cur_sec}" )
    if count > 0:
        global timing
        timing = window.after(100 ,count_down , count-1)
    else:
        start_button()
        mark = ("")
        work_sessions = math.floor(reps%2)
        for _ in range (work_sessions):
            mark += "✔"
            check.config(text = mark)


#----------------activating the start button ---------------------------------------
def start_button():
    global reps
    reps += 1
    if reps % 8 == 0:
        count_down(LONG_BREAK_MIN * 60)
        timer.config(text = " Break " , fg = RED)
    elif reps % 2 == 0:
        count_down(SHORT_BREAK_MIN * 60)
        timer.config(text=" Break ", fg=PINK)
    else:
        count_down(WORK_MIN * 60)
        timer.config(text=" Work ", fg= GREEN)

#----------------activating the reset button ---------------------------------------


def reset_button():
    window.after_cancel(timing)
    canvas.itemconfig(image_text , text = "00:00")
    timer.config(text = "Timer")
    check.config(text= " ")
    global reps
    reps = 0



#----------------------------interface--------------------------------------------------

timer = Label(text = " Timer " , fg = GREEN ,font = (FONT_NAME,48,"bold"),bg = YELLOW )
timer.grid(column = 1, row = 0)

start = Button(text = "Start" ,highlightthickness=0 , command=start_button)
start.grid(row = 2 , column = 0)

Reset = Button(text = "Reset" ,highlightthickness=0 ,command = reset_button)
Reset.grid(column = 2, row = 2  )

check = Label(fg = GREEN,bg = YELLOW ,highlightthickness=0)
check.grid(column = 1 , row = 3)



#----------------setting  the image ---------------------------------------



canvas = Canvas(width = 200 , height = 220,bg = YELLOW ,highlightthickness=0)
imagetomtao = PhotoImage(file = "tomato.png")
image = canvas.create_image(100,112,image =imagetomtao )
image_text = canvas.create_text(106,130, text = "00:00", fill = "white", font = (FONT_NAME,36,"bold") )
canvas.grid(column = 1 , row = 1)






window.mainloop()
