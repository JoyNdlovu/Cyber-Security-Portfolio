# Task 1

# Import the statistics module.
import statistics

# Store numbers in a list.
float_numbers = []

# Ask user to enter 10 float numbers.
for i in range(10):
    num = float(input(f"Enter numbers:"))
    float_numbers.append(num)

# Find the total.
total = sum(float_numbers)
print(total)

# Find the maximum index number.
max_index =  float_numbers.index(max(float_numbers))
print("Index of maximum:", max_index)

# Find the minimum index number.
min_index = float_numbers.index(min(float_numbers))
print("Index of minimum:", min_index )

# Calculate the average mean rounded to 2 decimal places.
average = round(statistics.mean(float_numbers), 2)
print("Average: ", format(average,".2f"))

# Find the median number.
median = statistics.median(float_numbers)
print("Median: ",median)


