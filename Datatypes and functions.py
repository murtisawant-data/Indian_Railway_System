#LIST

states =["Maharashtra","Kerla","Punjab","Tamil nadu","Gujarat"]
print("original list:",states)


#add elements
states.append("Karnataka")
states.insert(2,"Rajasthan")  #insert an index
print("after append & insert:",states)


 #extend with other list
states.extend(["Goa","Bihar"])
print("after extend:",states)


#remove elements
states.remove("Punjab")    # remove specific element
popped=states.pop()        #remove last element
print("removed element:",popped)
print("after remove & pop:",states)


#sorting and reversing
states.sort()
print("sorted list:",states)
states.reverse()
print("reversed list:",states)


#index and count
print("index of Kerla:", states.index("Kerla"))
print("count of Kerla:", states.count("Kerla"))

#copy and clear
copy_states=states.copy()
print("copied list:",copy_states)
states.clear()
print("cleared.list:",states)