from tkinter import *
window = Tk()

def miles_to_km():
     miles1 = float(miles_input.get())
     km1 = miles1 * 1.609
     km_result_label.config(text = km1)

window.title("mile to kilometer convertor")
window.minsize(width = 300, height =200 )

miles_input = Entry()
miles_input.grid(column = 1 , row = 0)

miles = Label(text="Miles ")
miles.grid(column = 2, row = 0)

is_equal_to = Label(text="is Equal To ")
is_equal_to.grid(column =0 , row = 1 )

km_result_label = Label(text = "0")
km_result_label.grid(row =1 , column = 1  )

km = Label(text="Km")
km.grid(column = 2 , row = 1)

Calculate_button = Button(text = "Calculate", command = miles_to_km)
Calculate_button.grid(column = 1, row = 2)


window.mainloop()