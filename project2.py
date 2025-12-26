import sys
from datetime import datetime

PASSWORD="Creamyy#"

print(" 📜 Welcome to Sony's Dairy 📜 ")
user_name =input("Enter your dairy password: ")

if user_name != PASSWORD:
    print("Incorrect Password", "Access Denied....")
    sys.exit()
else:
    print("Access Granted! ✌️ \n")

while True:

    print("----- Menu ------")
    print("1. Write a New Page 📒")
    print("2. View a Dairy 🔍 ")
    print("3. Exit ⌛")

    print("--------------------------")
    choice = input("Enter your choice:")
    if choice == "1":
        entry=input("Enter your Diary Entry:")
        date=datetime.now().strftime("%m/%d/%Y","%H:%M:%S")
        with open("secure_diary.txt","a") as file:
            file.write(f"\n[{date}]\n{entry}\n")
            print("Success!❤❤")

            print("-------------------")

    elif choice == "2":
        print("\n Your Diary Entries:")
        try:
            with open("secure_diary.txt","r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No Diary Entries Found")

            print("-------------------")

    elif choice == "3":
        print("Thank you for using Sony's Dairy 😊. See you soon!💕")
        break

    else:
        print("Invalid Choice, please try again ")

