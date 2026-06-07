
import json
with open("passwords.json", 'r') as file:
    data = json.load(file)

for key in data:
    print(key)

    
print("Welcome to the password search tool!")
website = input("Enter the website for which you want to search the password: ")
if website in data:
    print(f"username: {data[website]['username']}")
    print(f"password: {data[website]['password']}")
else:
    print("No password found for the website.")

