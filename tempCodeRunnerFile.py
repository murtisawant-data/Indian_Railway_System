def great(name):
    print(f"Hello! {name}! How are you?")


great("Disha")


# 2. Function without parameter
def welcome():
    print("Welcome to the Professional Course!")
    print("Let's learn Data Science!")


welcome()


# 3. Age verification
def age_verification():
    age = int(input("Enter your age: "))

    if age >= 18:
        print("Application for the license!")
    else:
        print("Try again next time.")


age_verification()


# 4. Login system using while loop
def login(user_name):
    password = input("Enter your password: ")

    while password != "murti152004":
        print("Wrong password!")
        password = input("Enter your password again: ")

    print(f"Hello! {user_name}")


login("Veena")
