# defining variables for indian_railway_system
train_name = "rajdhani express"
train_number = 12301
ticket_price = 2450.50
is_ac_available = True
seat_number = [1,2,3,4,5]

# showing the details using print functions
# print("train name:", train_name)
# print("train number:", train_number)
# print("train price:", train_number)
# print("ticket price:", ticket_price)
# print("is_ac_available:",is_ac_available)
# print("seat_number:", seat_number)

# showing the data types of the variables using type function
# print("the data type of train_name:",type(train_name))
# print("the data type of train_number:",type(train_number))
# print("the data type of ticket_price:",type(ticket_price))
# print("the data type of is_ac_available:",type(is_ac_available))
# print("the data type of seat_number:",type(seat_number))

# # Getting Pssenger Information
# print("\n== Indian Railway Booking System ==")
# passenger_name=input ("Enter passenger name:")
# age = int(input("enter age:"))
# destination = input("enter destination:")

# #display booking confirmation
# print("\n=== Booking Details ===")
# print(f"Passenger: {passenger_name}")
# print(f"Age: {age}")
# print(f"Destination: {destination}")
# print("Booking Confirmed!")

# #Arthimatic operators
# base_price=1500
# service_charge=100
# total_price=base_price + service_charge
# print(f"base price: ₹{base_price}")
# print(f"service charge: ₹{service_charge}")
# print(f"total price: ₹{total_price}")

# #comparison operator
# passenger_age=25
# senior_citizens_age= 60
# is_senior= passenger_age >= senior_citizens_age

# print(f"\nIs passenger senior citizen?{is_senior}")

# #logical operator
# has_ticket= True
# has_id_proof= True
# can_board = has_ticket and has_id_proof

# print(f"can board train?: {can_board}")

# # age base pricing
# age=int(input("enter passenger age:"))
# if age < 5:
#     price=0
#     category="Infant (free)"
# elif age < 12:
#     price= 750
#     category="Child(50% discount)"
# elif age >= 60:
#     price=1200
#     category="Seniors citizen (20% discount)"
# else:
#     price = 1500
#     category="Adult"

# print(f"category:{category}")
    
# print(f"Ticket price:₹{price}")


#for loop - display available trains

# trains=[
# {"name":"Radhani Express",
#  "number":12310,
#  "destiantion":"New Delhi"},
#  {"name":"Diva Passenger",
#  "number":22303,
#  "destiantion":"Sawantwadi"},
#  {"name":"Tutari Express",
#  "number":45033,
#  "destiantion":"Karnatak"}
# ]

# print("Available trains: ")
# for train in trains:
#     print(f"{train['number']}-{train['name']} to {train['destiantion']}")



#While loop -booking system menu
# print("\n== Booking Menu ===")
# choice=0
# while choice != 3:
#     print ("1. Book Ticket")
#     print ("2. Check status")
#     print ("3. Exit")
#     choice = int(input("Enter your choice:"))

#     if choice == 1:
#         print("Booking ticket......")
#     elif choice == 2:
#         print("checking status")
#     elif choice == 3:
#         print("Thankyou for using Indian Railway!")
#     else:
#         print("Invalid choice!")    



# def calculate_ticket_print(distance,class_type):
#     base_rate=0.5
#     if class_type=="sleeper":
#        multipler=1.0
#     elif class_type=="ac 3 tier":
#         multipler=1.5
#     elif class_type=="ac 2 tier":
#         multipler=2.0
#     elif class_type=="ac 1st class":
#         multipler=3.0
#     else:
#         multipler=1.0
#     price=distance * base_rate * multipler

#     return round(price,2)

# distance=500
# class_type="ac 2 tier"
# price=calculate_ticket_print(distance,class_type)

# print(f"price for {distance}km in {class_type}:₹{price}")






##ticket booking
# def book_ticket(passenger_name,age,destination,class_type="sleeper"):
#     ticket={
#         "passenger name":passenger_name,
#         "age":age,
#         "destination":destination,
#         "booking ID":f"BK{hash(passenger_name)% 10000:04d}"
#     }
#     return ticket

# def get_passenger_details(*args,**kwargs):
#     print("positional arguments:",args)
# print("keyword arguments:,kwargs")

# ticket1=book_ticket("rahul kumar",28,"mumbai")
# ticket2=book_ticket("priya singh",32,"delhi","AC 3 tier")

# print("\nticket 1:",ticket1)
# print("ticket 2:",ticket2)
# get_passenger_details("rahul",28,"mumbai",class_type="sleeper",meal_preference="veg")



# Trains details usibg build in functions

# train=[
#     {"name":"rajdhani","price":2500,"duration":16},
#     {"name":"shadabdi","price":1000,"duration":8},
#     {"name":"duronto","price":2000,"duration":12},

# ]
# #map
# train_name=list(map(lambda x:x['name'],train))
# print(f"\ntrain name:{train_name}")

# #filter 
# affortable_trains=list(filter(lambda x:x['price']<2200,train))
# print("affortable_trains:",[t["name"] for t in affortable_trains])

# #sorted
# sorted_by_price = sorted(train,key=lambda x:x["price"])
# print("sorted_by_price:",[t["name"] for t in sorted_by_price])



# class Trains:
#     def __init__(self, train_number, name, source, destination, total_seats):
#         self.train_number = train_number
#         self.name = name
#         self.source = source
#         self.destination = destination
#         self.total_seats = total_seats
#         self.available_seats = total_seats

#     def display_info(self):
#         print(f"{self.train_number} - {self.name}")
#         print(f"Route: {self.source} to {self.destination}")
#         print(f"Available seats: {self.available_seats}/{self.total_seats}")

#     def book_seats(self):
#         if self.available_seats > 0:
#             self.available_seats -= 1
#             return True
#         return False


# train1 = Trains(12301, "Rajdhani Express", "Howrah", "New Delhi", 500)
# train2 = Trains(12211, "Shatabdi Express", "Chennai", "Bangalore", 400)

# print("== Train Information ==")
# train1.display_info()
# print()
# train2.display_info()

# print("\n== Booking Tickets ==")

# if train1.book_seats():
#     print("Seat booked successfully in Rajdhani Express!")
#     train1.display_info()




# #Inheritance
# class Train:
#     def __init__(self,train_number,name,source,destination):
#         self.train_number=train_number
#         self.name = name
#         self.source = source
#         self.destination = destination

#     def get_info(self):
#         return f"{self.train_number} - {self.name}"
    
# class ExpressTrain(Train):
#     def __init__(self,train_number,name,source,destination,max_speed):
#         super().__init__(train_number,name,source,destination)
#         self.max_speed = max_speed

#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info} (Max Speed: {self.max_speed} km/h)"

# class PasengerTrain(Train):
#     def __init__(self, train_number, name, source, destination,stops):
#         super().__init__(train_number, name, source, destination)
#         self.stops = stops

#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info} (Stops: {len(self.stops)})"

# express = ExpressTrain(12301,"Rajdhani Express","Howrah","New Delhi",130)
# passesnger = PasengerTrain(11001, "Intercity Express","Mumbai","Pune",["Lonavala","Khandala"])

# print("==Train Types==")
# print(f"Express Train: {express.get_info()}")
# print(f"Passenger Train: {passesnger.get_info()}")

# class BankAccount:
#     def __init__(self,account_number,initial_balance=0):
#         self._account_number = account_number #protected attribute
#         self.__balance = initial_balance      #privet attribute

#     @property
#     def balance(self):
#         return self.__balance

#     @property
#     def account_number(self):
#         return self._account_number

#     def deposite(self,amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited Amount: ₹{amount}. New Balance: ₹{self.__balance}")
#         else:
#             print("Invalid Amount!!")

#     def withdraw(self,amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#             print(f"Withdrawn Amount: ₹{amount}. New Balance: ₹{self.__balance}")
#         else:
#             print("Invalid withdrawwal or insufficient funds!!")

# print("==Bank Account==")

# account = BankAccount("IR123456789")
# account.deposite(1000)
# account.withdraw(550)
# account._account_number
# print("Current Balance: ₹",account.balance)



# class ticket:
#     def __init__(self,passenger_name,train_name,seat_number):
#         self._passanger_name = passenger_name
#         self._train_name = train_name
#         self._seat_number = seat_number
#         self._is_confirmed = False

#     def confirm_ticket(self):
#          self._is_confirmed = True

#     def details(self):     
#         status="confirmed" if self._is_confirmed else "pending"
#         return{
    
#     "passenger:":self._passenger_name,
#     "train:":self.train_number,
#     "seat number:":self._seat_number,
#     "status: ":status
#     }    
        
# print("\n==ticket==")


# Create ticket
# ticket1 = ticket("Rahul", "Mumbai Express", 45)

# # Confirm ticket
# ticket1.confirm_ticket()

# # Print ticket details
# print("===== TICKET DETAILS =====")

# for key, value in ticket1.details().items():
#     print(f"{key}: {value}")



#polymorphism


# class PaymentMethod:
#     def process_payment(self, amount):
#         raise NotImplementedError("Subclass must implement this method!")


# class CreditCard(PaymentMethod):
#     def process_payment(self, amount):
#         return f"Processing ₹{amount} via Credit Card"


# class DebitCard(PaymentMethod):
#     def process_payment(self, amount):
#         return f"Processing ₹{amount} via Debit Card"


# class UPI(PaymentMethod):
#     def process_payment(self, amount):
#         return f"Processing ₹{amount} via UPI"


# class NetBanking(PaymentMethod):
#     def process_payment(self, amount):
#         return f"Processing ₹{amount} via Net Banking"


# def make_payment(payment_method, amount):
#     return payment_method.process_payment(amount)


# print("== Payment Methods ==")

# payments = [
#     CreditCard(),
#     DebitCard(),
#     UPI(),
#     NetBanking()
# ]

# for payment in payments:
#     print(make_payment(payment, 1500))




# class ticket:
#     def __init__(self,pnr,passenger_name):
#         self.pnr=pnr
#         self.passenger_name=passenger_name

#     def __str__(self):
#         return f"ticket(pnr:{self.pnr},passenger:{self.passenger_name})"

    
#     def __repr__(self):
#         return f"ticket(pnr:{self.pnr},passenger:{self.passenger_name})"

#     def __eq__(self, other):
#         if isinstance(other,ticket):
#             return self.pnr==other.pnr
#         return False

# print("==ticket magic methods==")    

# ticket1=ticket("1234567890","murti sawant")
# ticket2=ticket("1234567896","manthan sawant")
# ticket3=ticket("1234567855","mamata sawant")


# print(f"user-friendly:{ticket1}")
# print(f"developer-friendly:{repr(ticket)}")
# print(f"ticket1==ticket2:{ticket1==ticket2}")
# print(f"ticket1==ticket3:{ticket1==ticket3}")



#train schedule mamnagement
# train_schedule=[]

# train_schedule.append({
#     "number":123456,
#     "name":"rajdhani express",
#     "depature":"14:00",
#     "arrival":"10.30",
#     "duration":"20h 30m"
# })


# train_schedule.append({
#     "number":234798,
#     "name":"tjas express",
#     "depature":"11:00",
#     "arrival":"11.30",
#     "duration":"25hh 30m"
# })



   
# train_schedule.append({
#     "number":97864,
#     "name":"diva express",
#     "depature":"07:00",
#     "arrival":"11.30",
#     "duration":"4h 30m"
# })

# # #list
# print("train schedule")
# print(f"total trains: {len(train_schedule)}")

# first_train =train_schedule[0]
# print(f"first train:{first_train}")

# morning_trains= train_schedule[:1]
# print(f"morning train: {[t['name'] for t in morning_trains]}")

# print(morning_trains)



# def safe_file_read(filename):
#     try:
#         with open(filename,'r') as file:
#             return file.read()
#     except FileNotFoundError:
#         print (f"eroor:file'{filename}'not found!")  
#         return None
#     except PermissionError:
#         print(f"error: no permission to read{filename}") 
#         return None
#     except Exception as e:
#         print(f"error:error reading file{e}") 
#         return None

    
# def safe_file_write(filename,content):
#     try:
#         with open(filename,'w') as file:
#             file.write(content)
   
#         print (f"succcessfully wrote to {filename}")
#         return True
#     except PermissionError:
#         print(f" no permission to write{filename}") 
#         return False
#     except Exception as e:
#         print(f"error:error writing file{e}") 
#         return False



# def backup_file(filename):
#     try:
#         if filename:
#             backup_name= f"{filename}.backup."
#             with open(filename,'r')as original:
#                 content = original.read()
#             with open(backup_name,'w'):
#                 backup_name.write(content)
#             print(f"backup created:{backup_name}")
#             return True
#         else:
#             print(f"file: '{filename}'do not exist!")
#     except Exception as e:        
#             print(f"error:error creating backup {e}")
#             return False        


# print("==safe file operation==")

# content=safe_file_read("example.txt")

# safe_file_write("data.txt","sample booking data")

# backup_file("data.txt")
# content=safe_file_read("data.txt")

# if content:
#     print(f"file content: {content}")


# import string
# import re

# while True:
#     FirstName=input('enter you first name:')

#     if all(char in string.ascii_letters for char in FirstName) and FirstName.istitle():
#         print("entered firstname is{}".format(FirstName))
#         break

#     else:
#         print("invalid firstname, first letter should be capital!")


# while True:
#     LastName=input('enter you Last Name:')
#     if all(char in string.ascii_letters for char in LastName) and LastName.istitle():
#             print("entered LastNameame is{}".format(LastName))
#             break

#     else:
#          print("invalid Lastname")





# import string

# while True:
#     Contact = input("Enter your contact number: ")

#     if all(char in string.digits for char in Contact) and len(Contact) == 10:
#         print(f"Entered contact number is: {Contact}")
#         break

#     else:
#         print("Invalid entry! Please enter a 10-digit number.")


# while True:
#     email = input("Enter the email in the format of xyz@anywhere.com: ")

#     if re.match(r'^[\w\.-]+@[a-zA-Z0-9\.-]+\.[a-zA-Z]{2,}$', email):
#         print(f"Entered email is: {email}")
#         break

#     else:
#         print(f"Entered email is: {email} which is incorrect format! Please enter a valid email address")



# while True:
#     userName = input("Enter UserName: ")

#     if userName.istitle() and userName.isidentifier():
#         print("Entered userName is:", userName)
#         break

#     else:
#         print("Entered userName is:", userName)
#         print("Invalid userName! The first letter should be capitalized and the word should end with alphabets with no spaces.")



# import re

# pattern = re.compile (r'@[\w]+_\d+$')

# while True:
#     password = input("Enter password: ")

#     if pattern.match(password):
#         print("Entered password is:", password)
#         break

#     else:
#         print("Invalid password! The first letter should be capitalized & the word should end with alphabets with no spaces.")





# lastmail=f"""
# User {FirstName} {LastName},
# Your email{email} has been succesfully registered !!!!!!!!!!
# """
# print(lastmail)