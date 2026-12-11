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




class Gps:
    def location(self):
        return"current location:delhi"

class music:
    def play(self):
        print("playing music.....")

class smartcar(Gps,music):
    def start_trip(self):
        try:
            print(self.location())
            self.play()
            print("trip started successfully")
        except Exception as e:
            print("error during trip:",e)
        finally:
            print("system shutting down safely.")

car=smartcar()
car.start_trip()                
               


  
            









