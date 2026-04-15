# Task 23

# Calculation Program

def calculate(num1, num2, operator):
    """This function is for performing a basic 
    calculation based on the operator."""

    # Calculation based on given operator.
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        # Devide num by 0 to avoid crash.
        if num2 == 0:
            return "Error: Cannot divide by zero"
        return num1 / num2
    else:
        return "Error: Invalid operator"

def save_equation(equation):
    """This function is for saving
      the equation into a text file."""

    # Open file in append mode and save equation.
    with open("equations.txt", "a") as file:
        file.write(equation + "\n")

def show_equations():
    """This function is for
      displaying all saved equations."""

    try:
        # Reading to see if file exists.
        with open("equations.txt", "r") as file:
            print("\nPrevious Calculations:")
            print(file.read())
    except FileNotFoundError:
        # Handle the case where file does not exist.
        print(" Previous calculations not found.")

# ===== Main Program =====

while True:
    print("\n--- Calculator ---")
    print("1. Perform Calculation")
    print("2. Show Previous Calculations")
    print("3. Exit")

    choice = input("Choose an option: ")

    # ===== Option 1 =====
    if choice == "1":
        try:
            # User input with numbers and operators
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            # Calculate inputs
            result = calculate(num1, num2, operator)

            # Format equation
            equation =f"{num1} {operator} {num2} = {result}"

            print("Result:", equation)

            # Save if error happened.
            if "Error" not in str(result):
                save_equation(equation)

        except ValueError:
            # Invalid number input
            print("Invalid input. Please enter numbers only.")

    # ===== Option 2 =====
    elif choice == "2":
        show_equations()

    # ===== Option 3 =====
    elif choice == "3":
        print("Exiting program")
        break

    else:
        # Invalid menu selection.
        print("Invalid selection. Please try again.")
