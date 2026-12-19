#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
from fontTools.afmLib import readlines

#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: This method will help you: https://www.w3schools.com/python/ref_string_strip.asp

PLACEHOLDER = "[name]"

file = open("Input/Letters/starting_letter.txt")
letter = file.read()

names = open("./Input/Names/invited_names.txt")
txt = names.readlines()
for name in txt:
    name = name.strip()
    new_letter =letter.replace(PLACEHOLDER,name)
    print(new_letter)

    file = open(f"./Output/ReadyToSend/{name}.txt",mode="w")
    file.write(new_letter)

