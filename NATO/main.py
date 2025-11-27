
#Looping through dictionaries:
#for (key, value) in student_dict.items():
    #Access key and value
 #   pass

import pandas



#Loop through rows of a data frame


# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}
with open("alphabet.csv") as Alphabet:
   Alphabet1 = pandas.DataFrame(Alphabet)
new1 = {letter:code
    for (letter,code ) in Alphabet1.iterrows()
}
print(new1)
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
