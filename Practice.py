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
# def great(name):
#     print(f"Hello! {name}! How are you?")


# great("Disha")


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
# def login(user_name):
#     password = input("Enter your password: ")

#     while password != "murti152004":
#         print("Wrong password!")
#         password = input("Enter your password again: ")

#     print(f"Hello! {user_name}")


# login("Murti")


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def calculate_grade(self):
#         try:
#             avg=sum(self.marks)/len(self.marks)
#             if avg>=90:
#                 return "A+"
#             elif avg>=75:
#                 return "A"
#             elif avg>=60:
#                 return "B"   
#             else:
#                 return "c"
#         except ZeroDivisionError:
#             return"no marks entered!"


# #using the class
# s1=student("murti",[85,90,80])
# print(f"{s1.name}'s grade:{s1.calculate_grade()}")



# class FileReader:
#     @staticmethod
#     def read_file(filename):
#         try:
#             with open(filename,"r") as file:
#                 return file.read()
#         except FileNotFoundError:
#             return "file note fount. please check the file path."

# print(FileReader.read_file("sample.txt"))



# class bankaccount:
#     def __init__(self,owner,balance):
#         self._balance=balance
#         self.owner=owner

#     def deposite(self,amount):
#         if amount<=0:
#             raise ValueError("deposite must be positive!")
#         self._balance += amount


#     def get_balance(self):
#         return self._balance

# try:
#     acc=bankaccount("murti",20000)
#     acc.deposite(-500)
# except ValueError as e:
#     print("Transaction failed:",e)                
        
# class Shape:
#     def area(self):
#         raise NotImplementedError("Subclass must implement this method!")

# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius**2

# class Square(Shape):
#     def __init__(self,side):
#         self.side = side 
#     def area(self):
#         return self.side**2

# def show_area(shape):
#     try:
#         print(f"Area: {shape.area()}")
#     except Exception as e:
#         print("Error:", e)

# show_area(Circle(5))
# show_area(Square(4))           




# class employee:
#     company="techcorp"

#     def __init__ (self,name,salary):
#         self.name=name
#         self.salary=salary

#     @classmethod
#     def change_company(cls,new_name):
#         cls.company =new_name

# def validate_salary(emp):
#         try:
#             if emp.salary<0:
#                 raise ValueError("invalid salary")
#             print(f"{emp.name} works at {emp.company} and earns ₹{emp.salary}")     
#         except ValueError as e:
#             print("error:",e)


# e1=employee("murti",50000)
# e2=employee("mamata",80000)
# print(e1.company)
# print(e2.company)
# print(e1.name)
# print(e2.name)
# employee.change_company("nextgentech")
# print(e1.company)
# print(e2.company)
# validate_salary(e1)

    
 
# class engine:
#     def start(self):
#         print("engine started")

# class car:
#     def __init__(self,brand):
#         self.brand=brand
#         self.enginee=engine()

#     def drive(self):
#         try:
#             self.enginee.start()
#             print(f"{self.brand} car is moving...")
#         except AttributeError:
#             print("car has no engine!")

# my_car=car("honda")
# my_car.drive()




# class Gps:
#     def location(self):
#         return"current location:delhi"

# class music:
#     def play(self):
#         print("playing music.....")

# class smartcar(Gps,music):
#     def start_trip(self):
#         try:
#             print(self.location())
#             self.play()
#             print("trip started successfully")
#         except Exception as e:
#             print("error during trip:",e)
#         finally:
#             print("system shutting down safely.")

# car=smartcar()
# car.start_trip()           



# class vector:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y    
    
#     def __add__(self,other):
#         if not isinstance(other,vector):
#             raise TypeError("can only add vector to vector")      
#         return vector(self.x + other.x,self.y + other.y)


#     def __str__(self):
#         return f"({self.x}, {self.y})"  

# try:
#     v1=vector(2,3)
#     v2=vector(4,1)
#     print(v1 + v2)
#     print(v1 + 10)
# except TypeError as e:
#     print("error:",e)             


# from abc import ABC, abstractmethod

# # Parent class
# class payment(ABC):

#     @abstractmethod
#     def make_payment(self, amount):
#         pass


# # Child class
# class creditcard(payment):

#     def make_payment(self, amount):

#         if amount <= 0:
#             raise ValueError("Invalid payment amount!")

#         print(f"Paid ₹{amount} using credit card.")


# # Function outside the class
# def process_payment(payment_method, amount):

#     try:
#         payment_method.make_payment(amount)

#     except Exception as e:
#         print("Payment failed:", e)


# # Object creation
# p = creditcard()

# # Function calls
# process_payment(p, 1000)
# process_payment(p, -500)


#factorial
# def factorial(n):
#     if n==0:
#         return 1
#     return n  * factorial(n-1)

# print(factorial(5))


#fibonacci(n):
# def fibonacci(n):
#     if n <= 1:
#         return 0
#     return fibonacci(n-1) + fibonacci(n-2)
# fibonacci(5)
# print(fibonacci(5))


# def sum_of_digit(n):
#     if n==0:
#         return 0
#     return n % 10 + sum_of_digit(n//10)
# print(sum_of_digit(1234))


# def is_palindrom(s):
#     if s==s[::-1]:
#         return"true"
#     return"false"
# print(is_palindrom("murti"))
# print(is_palindrom("radar"))

# 1.nested if-elif with logical operator
# age=24
# income=30000
# credit_score=700

# if age < 18:
#     print("minor")
# elif age >= 18 and age < 30:
#     if income >= 40000 and credit_score > 650:
#         print("eligible for young adult loan")
#     elif income < 40000 or credit_score<= 650:
#         print("not eligible for loan")    
#     else:
#         print("needs review")
# else:
#     print("adult application")


#looping through dictionary with condition
# student={
#     "murti":88,
#     "janvhi":95,
#     "neha":55,
#     "harsh":79
# }
# for name,score in student.items():
#     if score < 60:
#         print(f"{name} has failed")
#     elif score >= 90:
#         print(f"{name} has outstanding")
#     else:
#         print(f"{name} has passed")    



#loop over list of distionaries with multiple conditions
# employees=[
#     {"name":"amit","dept":"IT","salary":60000},
#     {"name":"rita","dept":"HR","salary":40000},
#     {"name":"sonia","dept":"IT","salary":70000}
# ]

# for emp in employees:
#     if emp["dept"]=="IT" and emp["salary"]>50000:
#         print(f"{emp['name']} is senior IT  staff")
#     if emp["dept"]=="HR" and emp["salary"]<50000:
#         print(f"{emp['name']} is HR or low salary")
#     else:  
#         print(f"{emp['name']} is normal staff")  



#looping with enumerate and multiple conditions
# fruit=["apple","banana","cherry","date"]
# for idx,fruit in enumerate(fruit):
#     if idx % 2 ==0:
#         print(f"even index fruit:{fruit}")
#     else:
#         print(f"odd index fruit:{fruit}")    


# class InvalidAgeError(Exception):
#     pass
# def register_vector(age):
#     if age < 18:
#         raise InvalidAgeError("age must be 18 or above to register")
#     print("voter registered successfully")


# try:
#     register_vector(11)
# except InvalidAgeError as e:
#     print("registeration failed:",e)        


# class NegativeValueError(Exception):
#     def __init__(self,value,message="negative value are not allowed"):
#         self.value=value
#         self.message=message
#         super().__init__(f"{message}:{value}")

# def square_root(x):
#         if x < 0:
#             raise NegativeValueError(x)
#         return x ** 0.5
# try:
#     result=square_root(-25)
# except NegativeValueError as e:
#     print(f"error: {e},value: {e.value}") 
    
       



# class BankingError(Exception):
#     pass


# class InsufficientFundsError(BankingError):
#     def __init__(self, balance, withdraw_amount):
#         self.balance = balance
#         self.withdraw_amount = withdraw_amount

#         super().__init__(
#             f"Balance: {balance}, Withdrawal: {withdraw_amount}"
#         )


# class InvalidAccountError(BankingError):
#     pass


# def withdraw(balance, amount):
#     if amount > balance:
#         raise InsufficientFundsError(balance, amount)

#     print("Withdrawal successful!")


# try:
#     withdraw(500, 2000)

# except BankingError as e:
#     print("Bank Error:", e)

            



# import logging

# logging.basicConfig(level=logging.ERROR)

# class FileProcessingError(Exception):
#     def __init__(self, filename, msg):
#         self.filename = filename
#         super().__init__(f"{msg} | File: {filename}")


# def process_file(name):
#     try:
#         with open(name, 'r') as f:
#             return f.read()

#     except FileNotFoundError as e:
#         logging.error(f"File not found: {name}")
#         raise FileProcessingError(
#             name, "Unable to process file"
#         ) from e


# try:
#     process_file("data.txt")

# except FileProcessingError as e:
#     print("Caught custom exception:", e)






# class EcommerceError(Exception):
#     pass

# class PaymentFailedError(EcommerceError):
#     pass

# class OutOfStockError(EcommerceError):
#     pass

# class InvalidCouponError(EcommerceError):
#     pass


# def process_payment():
#     import random
#     return random.choice([True, False])


# def place_order(item, stock, coupon=None):

#     if stock <= 0:
#         raise OutOfStockError(f"{item} is out of stock")

#     if coupon and coupon != "DISCOUNT50":
#         raise InvalidCouponError(f"Coupon ({coupon}) is invalid")

#     if not process_payment():
#         raise PaymentFailedError("Payment could not be completed")

#     print("Order placed successfully!")


# try:
#     place_order("Laptop", stock=10, coupon="SAVE20")

# except EcommerceError as e:
#     print("Order Error:", e)



class ValidationError(Exception):
    pass


class MissingFieldError(ValidationError):
    pass


class InvalidEmailError(ValidationError):
    pass


def validate_user(user):
    errors = []

    # Check name
    if not user.get("name"):
        errors.append(MissingFieldError("Missing name"))

    # Check email
    if "@" not in user.get("email", ""):
        errors.append(InvalidEmailError("Invalid email format"))

    # Raise multiple exceptions
    if errors:
        raise ExceptionGroup("Validation failed", errors)


try:
    validate_user({"email": "user@example.com"})

except* MissingFieldError as e:
    print("Missing field errors:", e)

except* InvalidEmailError as e:
    print("Invalid email errors:", e)