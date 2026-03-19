#Capstone project

import math

# user display 
print("Investment - to calculate the amount of interest you'll earn on your investment.")
print("Bond - to calculate the amount you'll have to pay on a home loan.")
print(" ")

# user input on bond or investment
user_input = input("Enter either ''investment'' or ''bond'' from the menu above to proceed: ")
user_input = user_input.lower()

# if-statement for investment
if user_input == "investment":
    amount = float(input("how much are you depositing: R"))
    interest_rate = int(input("Enter your interest rate (Enter number only): "))/100
    years = float(input("Number of years to invest: "))
    print(" ")
    interest = input("Choose between ''simple'' or ''compound'' interest: ")
    interest = interest.lower() #lower user input to allow incase upper case words are used

#if user choose simple interest.
    if interest == "simple":
        simple_interest = amount*(1+interest_rate*years) #simple interest formula
        print(f"Your {interest} interest investment in {years:.0f} years will be: R{simple_interest:.2f}")

#if user choose compound interest.
    elif interest == "compound":
        compound_interest = amount*math.pow((1+interest_rate), years) # compound-interest formula
        print(f"Your {interest} interest investment in {years:.0f} years will be: R{compound_interest:.2f}")

    else:
        print("Error: Please enter ''simple'' OR ''compound''.")

#if user selects bond,
elif user_input == "bond": 
    value = float(input("Enter your present value: R"))
    interest_rate = int(input("Enter your interest rate (Enter number only): ")) #To calculate annual rate divide by 100 then divide by 12 months. 
    months = float(input("Number of months planning to repay: "))

    repayment = (((interest_rate/100)/12)*value)/(1-(1+((interest_rate/100)/12))**(-months)) #bond repayment formula
    print(f"Your monthly repayment will be: R{repayment:.2f}")

#if user enters wrong information, an error will pop up.
else:
    print("Error!!")


    
   

