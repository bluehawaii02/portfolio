class user:
    def __init__(self, Name, Age, Password):
        self.name = Name
        self.age = Age
        self.password = Password

    def __str__(self):
        return f"user:{self.name},Age:{self.age},password:{self.password}"

users = []
new_user = user
users.append(new_user)



def add_user():
    Name=input("Enter new user name:")
    users.append(Name)
    Age=input("Enter new user age:")
    users.append(Age)
    Password=input("Enter new user password:")
    users.append(Password)
    print("User added successfully")

def view_user():
    choice=input("Enter user name:")
    if len(users)==0:
        print("No users in system")
    elif choice in users:
        for user in users:
            print(user)
    else:
        print("User not found")

def remove_user():
    pass

def exit_system():
    print("Exiting system")
    breakpoint()



while True:
    print("1.Add a new user")
    print("2.View system users")
    print("3.Remove a user")
    print("4.Exit")
    choice=input("Enter your choice:")
    if choice=="1":
       add_user()
    elif choice=="2":
       view_user()
    elif choice=="3":
       remove_user()
    elif choice=="4":
       exit()
    else:
       print("Invalid option") 