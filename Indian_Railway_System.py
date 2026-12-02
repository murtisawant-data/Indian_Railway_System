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






