Train_name="Vande Bharat"
Train_number=20902
Ticket_price=3045.40
is_ac_available=True
seat_number=[1,2,3,4,5,6,7]

#print("Train name:", Train_name)
# print("Train number:", Train_number)
# print("Ticket price:", Ticket_price)
# print("is_ac_available:",is_ac_available)
# print("seat_number:", seat_number)

# print("the data type of Train_name:",type(Train_name))
# print("the data type of Train_number:",type(Train_number))
# print("the data type of Ticket_price:",type(Ticket_price))
# print("the data type of is_ac_available:",type(is_ac_available))
# print("the data type of seat_number:",type(seat_number))



# #for loop
# for i in range(0,11):
#     print(i)

# for i in range(1,21):
#         if i %2 == 0:
#             print(i)

# for i in range(1,21):
#     if i %2 !=0:
#         print(i)            

# num =5

# for i in range(1,11):
#     print(num,"x",i,"=",num*i)

# total=0

# for i in range(1,11):
#     total=total+i

# print("total:",total)

# num=5
# fact=1

# for i in range(1,num+1):
#     fact=fact*i

# print("factorial:",fact)


# chars = "Python"

# for char in chars:
#     print(char)

# names = ["Janhavi","Neha","Murti","Harsh",]

# for name in names:
#     print(name)

# num = [10,25,484,65,14,354,275,333,58.77]
# largest = num[0]

# for i in num:
#     if i > largest:
#         largest =  i

# print("The Largest number: ", largest)

# text = "Hello! Good Morning"
# count = 0

# for char in text:
#     if char in "aeiou":
#         count += 1

# print("Number of Vowels: ",count)


# #while loop
# i=1
# while i <= 10:
#     print(i)
#     i += 1

# i=1
# total=0

# while i <=10:
#     total += i
#     i += 1
    
# print("total:",total)





# num =12345
# reverse = 0
# while num >0:
#     digit=num % 10
#     reverse=reverse*10+digit
#     num//=10
# print("Reverse number:",reverse)
# num=123456
# count=0
# while num>0:
#     num //= 10
#     count +=1
# print ("The number of didgits:",count)        





# correct_number=4

# guess=int(input("Enter a number:"))

# while guess != correct_number:
#     print("wrong number!!")

#     guess = int(input("Enter a number:"))
#     print("correct guess!!")



#Loop control statement
# for i in range(20):
#     if i == 12:
#         break 
#     print(i)

# for i in range(20):
#     if i == 12:
#          continue 
#     print(i)
        

# 1. Function with parameter
def great(name):
    print(f"Hello! {name}! How are you?")


great("Disha")


# 2. Function without parameter
# def welcome():
#     print("Welcome to the Professional Course!")
#     print("Let's learn Data Science!")


# welcome()


# # 3. Age verification
# def age_verification():
#     age = int(input("Enter your age: "))

#     if age >= 18:
#         print("Application for the license!")
#     else:
#         print("Try again next time.")


# age_verification()


# # 4. Login system using while loop
def login(user_name):
    password = input("Enter your password: ")

    while password != "murti152004":
        print("Wrong password!")
        password = input("Enter your password again: ")

    print(f"Hello! {user_name}")


login("Murti")











