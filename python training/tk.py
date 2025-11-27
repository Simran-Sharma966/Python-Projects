from tkinter import *
window = Tk()
window.title("login page ")
window.config(padx = 80 , pady = 80)



userid = Label(text = "username")
userid.grid (row = 2 , column = 3 )
e = Entry()



password = Label( text = "password ")
password.grid(row = 3 , column = 3 )


submit = Button(text = "Submit")
submit.grid(row = 4 , column  = 4 )





window.mainloop()

