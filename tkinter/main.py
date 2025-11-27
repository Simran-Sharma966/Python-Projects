from tkinter import *
window = Tk()

window.title("my first gui")
window.minsize(width=500,height=500)



my_label = Label(text =" My text " )
my_label.pack()
my_label["text"] = "My text "
my_label.config(text = "My Text ")
def clicked():
    my_label.config(text =input.get())
    print("clicks")






button = Button(text="calculate" , command = clicked)
button.pack()
input = Entry(width = 10)
input.pack()





window.mainloop()
