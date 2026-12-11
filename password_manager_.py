import random
import string

passwords={}
#load exiting password file 
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            # strip is used to remove the withe space and split is used to split the string into tow string from the ":"
            website, pwd = line.strip().split(":")
            passwords[website]=pwd

except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n____PERSONAL PASSWORD MANAGER____")
    print("1   Save Password")
    print("2   View Password")
    print("3   Generat Password")
    print("4   Exit")

    choice =input("\nEnter Your Choice:")

    if choice =="1":
        site = input("Enter Website: ")
        pwd = input("Enter Password: ")

        passwords[site]=pwd

        with open("passwords.txt","a") as file:
            file.write(f"{site}:{pwd}\n")
        print("saved !")

    elif choice =="2":
        if not passwords:
            print("Not have any pass*** saved !")

        else:
            for site,pwd in passwords.items():
                print(site,":",pwd)

    elif choice =="3":
        print("\n GENERATED PASSWORD : ", generate_password())

    elif choice =="4":
        print(" <<<< Exited Program >>>>")
        break

else :
    print("<<< In-valid input >>>")




