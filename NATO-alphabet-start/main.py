import pandas

nato_phonetic_alphabet = pandas.read_csv("NATO-alphabet-start\\nato_phonetic_alphabet.csv")

student_dict = {
    "student": ["Angela", "James", "Lily"], 
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

student_data_frame = pandas.DataFrame(student_dict)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
    pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
nato_phonetic_alphabet_dict = {row.letter:row.code for (index,row) in nato_phonetic_alphabet.iterrows()}
print(nato_phonetic_alphabet_dict)
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

def get_nato_phonetic():
    user_words = input("enter words: ")
    try:
        user_code = [nato_phonetic_alphabet_dict[letter] for letter in user_words.upper()]
    except KeyError:
        print("Sorry, only letters in the alphabet please.")
        get_nato_phonetic()
    else:
        print(user_code)

get_nato_phonetic()
