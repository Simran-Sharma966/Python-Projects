from tkinter import *
from random import choice , randint,shuffle
from tkinter import messagebox
import pyperclip
import json
window = Tk()
window.title("Password Generator")
window.config(padx = 80 ,pady = 80)

def Generate_Password():

    uppercase_alphabets = [chr(i) for i in range(65, 91)]
    lowercase_alphabets = [chr(i) for i in range(97, 123)]
    numbers = ["1","2","3","4","6","7","9","0","5"]
    special_characters = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=',
                          '>', '?', '@', '[',']', '^', '_', '`', '{', '|', '}', '~']

    password_upper = [choice(uppercase_alphabets) for _ in range(randint(1,4))]
    password_lower = [choice(lowercase_alphabets) for _ in range(randint(1, 4))]
    password_symbol = [choice(special_characters) for _ in range(randint(1, 4))]
    password_num =[choice(numbers) for _ in range(randint(1,4))]
    password_list = password_upper + password_symbol +password_lower + password_num
    shuffle(password_list)
    pass1 =" "
    for char in password_list:
        pass1 += char

    copied = passward.insert(0,pass1)
    pyperclip.copy(pass1)

def merge(*new_data):




def save():
    web = webname.get()
    pass2 = passward.get()
    webs = input_email.get()
    new_data = {[{web:

                    {
                        "email": webs,
                        "password": pass2
                    }}]}
    if len(web)==0 or len(pass2) ==0 or len(webs) == 0:
        messagebox.showinfo(title = "Empty" , message=" cant add the empty string")
    else:
        is_ok = messagebox.askokcancel(title = web , message= f"These are the details that you have entered \n E.mail = {webs}\n passward = {pass2}\n")

        if is_ok:
           with open("data.json" , 'a') as data_file:
               if len(new_data) ==  0:
                   json.dump(new_data , data_file, indent = 4 )
                   input_email.delete(0,END)
                   passward.delete(0,END)
                   webname.delete(0,END)

               else:
                   json.append(new_data)



input_email = Entry(width = 27)
input_email.grid(column = 1 , row = 2)

webname = Entry(width = 27)
webname.grid(column = 1 , row = 1)


passward = Entry(width = 27)
passward.grid(column = 1 , row = 3)



website = Label(text = "Website ",font = ("Courier" ,24))
website.grid(column = 0,row = 1)

Email = Label(text="Email/Username",font = ("Courier" , 24))
Email.grid(column = 0,row = 2 )

Pass = Label(text = "Password ",font = ("Courier" , 24))
Pass.grid(column = 0,row = 3)

gen = Button(text = "Generate Password" , command = Generate_Password)
gen.grid(column = 2 , row = 3)


add = Button(text = "Add" , command = save)
add.grid(column = 1 , row = 4)

search_way= Button(text =" Search" )
search_way.grid(column =2  , row =1 )




canvas = Canvas(width =200 , height = 220 )
image = PhotoImage(file = "logo.png")
canvas.create_image(80 , 80,image = image)
canvas.grid(column = 1 ,row = 0)















window.mainloop()