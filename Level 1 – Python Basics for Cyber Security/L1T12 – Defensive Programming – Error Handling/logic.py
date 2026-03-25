#Logic Task

# The program calculates the average of three numbers but has a logical error.

num1 = 10
num2 = 20
num3 = 30

# Logical Error: Missing parentheses around the addition.
# BODMAS rule will not be followed, 
# and Python will divide num3 by 3 first, then add the others.
average = num1 + num2 + num3 / 3

# The output will be = 40.0, but the correct average (10+20+30)/3 = 20.0.
print(f"The average of the numbers is: {average}")