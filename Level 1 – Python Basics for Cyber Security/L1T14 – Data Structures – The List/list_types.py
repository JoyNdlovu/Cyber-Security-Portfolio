# Task
  
friends_names = ["Sharon Ndlovu" , "Victor Ndlovu" , "Joy Smith"]

# first friends name.
print(f"First friend name: {friends_names[0]}")

# last friends name.
print(f"Last friend name: {friends_names[-1]}")

# length of list.
print(f"The length of the list: {len(friends_names)}")

friends_ages = [22, 21, 23]
print(" ")

# for-loop for printing each friend with their exact age match on list
for i in range(len(friends_names)):
    print(f"{friends_names[i]} is {friends_ages[i]} years old")
    