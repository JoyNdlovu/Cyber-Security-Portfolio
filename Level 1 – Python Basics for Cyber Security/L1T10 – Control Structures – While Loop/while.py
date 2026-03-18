#Task:

total = 0
count = 0

while True:
    num = int(input("Enter a  number or (-1 to stop): "))
    
    if num == -1:
        break

    total += num #adding number to the total
    count += 1 #increase the count of numbers entered

    if count > 0:
        average = total / count
        print(f"Total is: {total}")
        print(f"Average is: {average:.0f}")
    else:
        print("Error!! Please enter integers")