# Task 1

print("Enter your Swimming, Cycling and Running time in Minutes")
swimming = float(input("Enter your Swimming Time: "))
cycling = float(input("Enter your Cycling Time: "))
running = float(input("Enter your Running Time: "))
print(" ")
total_time = swimming+cycling+running
total_time = int(total_time)
print(f"Total Time taken is: {total_time} minutes")

if total_time >= 0 and total_time <= 100: 
    award = "Provincial Colours"

elif total_time >=101 and total_time <= 105:
    award = "Provincial Half Colours"
    
elif total_time >=106 and total_time <=110:
    award = "Provincial Scroll"
else:
    award = "No Award"

print(f"Award: {award}")
