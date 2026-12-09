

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
