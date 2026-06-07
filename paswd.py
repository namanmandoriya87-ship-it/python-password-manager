import string
import random
import json
import os
length = int(input("Enter the length of the password: "))
character=(
    string.ascii_letters+string.digits+string.punctuation+string.ascii_lowercase+string.ascii_uppercase
)
password="".join(random.choice(character)
                 for i in range(length))

website=input("Enter the website for which you want to save the password: ")
username=input("Enter the username for the website: ")
data={}
if os.path.exists("passwords.json"):
    try:
        with open("passwords.json","r") as file:
            data=json.load(file)
            print(data)
    except json.JSONDecodeError:
        print("The password file is empty or corrupted. Starting with an empty password list.")
else:
    print("No existing password file found.")

data[website]={
    "username":username,
    "password":password
}

file=open("passwords.json","w")
json.dump(data,file,indent=4)
file.close()

