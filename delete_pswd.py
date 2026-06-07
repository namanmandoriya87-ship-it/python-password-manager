import json
with open("passwords.json", 'r') as file:
    data = json.load(file)
for key in data:
    print(key)
website = input("Enter the website for which you want to delete the password: ")
if website in data:
    del data[website]
    with open("passwords.json", 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Password for {website} has been deleted.")
else:
    print("No password found for the website.")
