from smtplib import SMTP

my_email = "simranshkvs@gmail.com"

connection = SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user= my_email , password= "dbyaenimhzcunoun")
connection.sendmail(from_addr= my_email , to_addrs="divyasharma0260106@gmail.com" ,msg = "subject :Hello\n\n This is the body of my emal")
connection.close()




