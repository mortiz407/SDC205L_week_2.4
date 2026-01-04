#Getting information to get the date and time
from datetime import datetime
#Display application name
print("ManOrt0727's Excel Spreadsheet Automation Menu")
#Dispaly the menu options
#this is a dictionary like menu
#with number on how to find the item and text or description of the item
menu = {
    "1": "Input Data",
    "2": "View Current Data",
    "3": "Generate Report"}
#for loop
#the .items lets us get the number and text from our menu
#n= number and t = text
for n, t in menu.items():
    #dispalys it together so user can see "1. Input Data"
    print(f'{n}. {t}')
#Asking user to enter their option
user_input = input("Enter a number: ")
#if the user input a number from the menu it will display the message
if user_input in menu:
    print(f'You selected {user_input} at {datetime.now()}')
#if the user input a number that is not in the menu they will get this instead
else:
    print("Error: invalid choice selected")
