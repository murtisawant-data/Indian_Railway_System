
import string

while True:
    Contact = input("Enter your contact number: ")

    if all(char in string.digits for char in Contact) and len(Contact) == 10:
        print(f"Entered contact number is: {Contact}")
        break

    else:
        print("Invalid entry! Please enter a 10-digit number.")
