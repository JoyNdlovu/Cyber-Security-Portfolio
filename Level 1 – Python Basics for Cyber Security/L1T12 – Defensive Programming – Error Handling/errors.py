# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

print("Welcome to the error program") # Syntax error, missing parentheses
print("\n") # Syntax error, indentation and missing parentheses

# Variables declaring the user's age, casting the str to an int, and printing the result
age_Str = "24" # Runtime error, int() can covert digit string not words
               # Syntax errors, identation and fixed "==" to "=" as the value is not used for comparison.

age = int(age_Str) # Syntax error, indentation fixed 
print("I'm" + age + "years old.") # Syntax & Runtime errors, indentation error and age must be converted to a string to be linked.

# Variables declaring additional years and printing the total years of age
years_from_now = "3" # Syntax and logical error, indentation & Removed qoutes around 3 to be read as integer and perfom calculations
total_years = age + years_from_now # Syntax error, indentation fixed

print("The total number of years:" + str(total_years))
# Syntax error, missing parentheses
# Logical error, printing the variable total_years instead of the string "answer_years".

# Variable to calculate the total number of months from the given number of years and printing the result
total_months = (total_years + 0.5) * 12 
# Logical error, 'total' was not defined; changed to 'total_years'.
# Logical error, To reach the HINT of 330, we add the 6 months or 0.5 years.

print("In 3 years and 6 months, I'll be " + str(int(total_months)) + " months old")
# Syntax error, missing parentheses
# Runtime error, cast total_months to a string for printing.

#HINT, 330 months is the correct answer

