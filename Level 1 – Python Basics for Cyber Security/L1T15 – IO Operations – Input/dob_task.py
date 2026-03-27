# Pracical Task

names = [] # names list to store names
dob = [] # dob list to store seperated dates

with open("DOB.txt", "r") as file: # Opening & reading file
    for line in file:
        words = line.split() # Split lines to single words

        # Combine back the words into single string
        names.append(" ".join(words[:2]))

        # Birthdates only
        dob.append(" ".join(words[2:]))

print("Names")
for name in names: # for-loop to go through names & list 
    print(name)

print("\nBirthdate") 
for date in dob: # for-loop to go through the dates of birth & list
    print(date)
