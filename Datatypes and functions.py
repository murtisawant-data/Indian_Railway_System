#LIST

# states =["Maharashtra","Kerla","Punjab","Tamil nadu","Gujarat"]
# print("original list:",states)


# #add elements
# states.append("Karnataka")
# states.insert(2,"Rajasthan")  #insert an index
# print("after append & insert:",states)


#  #extend with other list
# states.extend(["Goa","Bihar"])
# print("after extend:",states)


# #remove elements
# states.remove("Punjab")    # remove specific element
# popped=states.pop()        #remove last element
# print("removed element:",popped)
# print("after remove & pop:",states)


# #sorting and reversing
# states.sort()
# print("sorted list:",states)
# states.reverse()
# print("reversed list:",states)


# #index and count
# print("index of Kerla:", states.index("Kerla"))
# print("count of Kerla:", states.count("Kerla"))

# #copy and clear
# copy_states=states.copy()
# print("copied list:",copy_states)
# states.clear()
# print("cleared.list:",states)




#Tuple
# cities = ("mumbai","delhi","bengluru","chennai","kolkata","chennai","mumbai")
# print("tuple:",cities)

# #count
# print("count of mumbai:",cities.count("mumbai"))


# #index
# print("index of chennai:",cities.index("chennai"))

# #length
# print("length:",len(cities))

# #membership
# print("delhi in tuple?","delhi" in cities)

# #min & max (alphabetical)
# print("min:",min(cities))
# print("max:",min(cities))         



# # dictionary
# capitals={
#     "maharashtra":"mumbai",
#     "kerla":"thiruvmanthapuram",
#     "tamil nadu":"chennai",
#     "gujarat":"gandhinagar"}

# print("dictionary:",capitals)

# #get and access
# print("capitals of kerla",capitals.get("kerla"))

# #key,values,item
# print("states:",capitals.keys())
# print("capitals:",capitals.values())
# print("pairs:",capitals.items())

# #update & add
# capitals.update({"karnataka":"bengluru"})
# capitals["punjab"]="chandigarh"
# print("after update:",capitals)

# #remove
# capitals.pop("tamil nadu")
# capitals.popitem()
# print("after pop & popitem:",capitals)

# #copy & clear
# copy_caps = capitals.copy()
# capitals.clear()
# print("copied:",copy_caps)
# print("cleared:",capitals)



# #sets
# languages={"hindi","english","marathi","tamil","telugu"}
# print("original set:",languages)

# #add & remove
# languages.add("gujurati")
# languages.discard("english")
# print("after add & discard:",languages)

# #set operations
# south={"tamil","telgu","kannada"}
# print("union:",languages.union(south))
# print("interaction:",languages.intersection(south))
# print("difference:",languages.difference(south))
# print("symmetric difference:",languages.symmetric_difference(south))


# #copy & clear
# copy_lang=languages.copy()
# languages.clear()
# print("copied:",copy_lang)
# print("cleared:",languages)




# def add(a,b):
#     return a+b 

# def multiply(x,y):
#     print(x*y)
    
#     add(2,3)
#     multiply(2,3)
    
#     print("add:",add(2,3))
#     print("multiply:",multiply(2,3))

# def student(name,age):
#     print(f"{name} is {age} years old!")

# student(age=27,name="murti")

# def total_score(*marks):
#     print("marks:",marks)
#     print("total score:",sum(marks))
#     import numpy as np
#     print("percentage:",np.mean(marks))
# total_score(85,97,99)


# def employee_details(**details):
#     for key,value in details.items():
#         print(key,":",value)

# employee_details(
#     emp_name="murti",
#     age=22,
#     departments="IT",
#     salary="40k"
# )


# #string 
# movie="sholay is a classic bollywood movie"
# print ("original:",movie)

# #case
# print(movie.upper())
# print(movie.lower())
# print(movie.title())
# print(movie.capitalize())
# print(movie.swapcase())

# #check
# print(movie.startswith("sholay"))
# print(movie.endswith("movie"))
# print("Is alpha?",movie.isalpha()) #space break alpha
# print("Is Digit?",movie.isdigit())

# #find & replace
# print("find 'classic':",movie.find("classic"))
# print(movie.replace("classic","legentary"))

# #split & join
# words=movie.split()
# print("split:",words)
# joined="-".join(words)
# print("joined:",joined)

# #strip
# line ="    jai hind    "
# print("stripped:",line.strip())
# print("left strip:",line.lstrip())
# print("right strip:",line.rstrip())

# #count & index
# print("count of 'o':",movie.count("o"))
# print("index of 'bollybood':",movie.index("bollywood"))

# #length
# print("length:",len(movie))



# #date & time
# import datetime

# #current date & time
# now=datetime.datetime.now()
# print("Now:",now)

# #Today
# today=datetime.date.today()
# print("today:",today)

# #specific date(republic date)
# republic_day=datetime.date(1950, 1, 26)
# print("republic day:",republic_day.strftime("%d-%B-%Y"))

# #time difference
# diff=today-republic_day
# print("days since republic day:",diff.days)

# #current components
# print("year:",now.year)
# print("month:",now.month)
# print("day:",now.day)
# print("hour:",now.hour)
# print("minute:",now.minute)
# print("second:",now.second)

# #create a time object
# t=datetime.time(10,30,15)
# print("custom time:",t)

# #combine date & time
# dt=datetime.datetime.combine(today,t)

# #formatting
# print("formatted:",now.strftime("%A, %d %B %Y, %I:%M %p"))

