# Practical Task 26

# Capstone Project

# The shoe class
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
    # A constructor for storing shoe details.
        # The shoe attributes
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
    # A method for returning the cost of the shoe.
        return self.cost

    def get_quantity(self):
    # A method that returns the quantity of the shoes.
        return self.quantity

    def __str__(self):
    # A method for returning the shoe details as a string.
        return(
            f"Country: {self.country}, "
            f"Code: {self.code}, "
            f"Product: {self.product}, "
            f"Cost: {self.cost}, "
            f"Quantity: {self.quantity}"
              )

# The Shoe list
shoe_list = []# The list is used to store a list of objects of shoes.

def read_shoes_data():
# A function for reading shoe data from inventory.txt.
    try:
        with open("inventory.txt", "r") as file:
            next(file)
            for line in file:
                data = line.strip().split(",")
                if len(data) == 5: 
                    country, code, product, cost, quantity = data
                    shoe = Shoe(country, code, product, cost, quantity)
                    shoe_list.append(shoe)

        print("\nThe shoe details have been successfully loaded.\n")

    except FileNotFoundError:
        print("\nError - the ''inventory.txt'' file not found.\n")

    except Exception as error:
        print(f"\nAn error has occured - {error}\n")

def capture_shoes():
# A function for capturing a new shoe from user input.
    
    try:
        country = input("Enter the country: ").title()
        code = input("Enter the code: ").upper()
        product = input("Enter the product name: ").title()
        cost = float(input("Enter the cost of the shoe: "))
        quantity = int(input("Enter the quantity of shoes: "))

        new_shoe = Shoe(country, code, product, cost, quantity)
        shoe_list.append(new_shoe)

        # Saving the new shoe into invetort.txt file
        with open("inventory.txt", "a") as file:
            file.write(f"\n{country},{code},{product},{cost},{quantity}")
        print("\nThe new shoe has been successfully added.\n")

    except ValueError:
        print("\ninvalid input - Cost must be a number or decimal number and quantity must be a whole number.\n")

def view_all():
# A function for showing all shoes in the shoe list.

    if len(shoe_list) == 0:
        print("\nThere are no shoes to display.\n")
    else:
        print("\nAll Shoe Details: ")
        for shoe in shoe_list:
            print(shoe)
        print()

def update_file():
# A function for rewriting the inventory.txt file with updated information.

    with open("inventory.txt", "w") as file:
        file.write("Country,Code,Product,Cost,Quantity\n")
        for shoe in shoe_list:
            file.write(
                f"{shoe.country},{shoe.code},{shoe.product},{int(shoe.cost)},{shoe.quantity}\n"
            )

def re_stock():
# A function is for finding the shoe with the lowest quality and updating it.
    if len(shoe_list) == 0:
        print("\nNo shoe data available.\n")
        return
    
    lowest_shoe = min(shoe_list, key=lambda shoe: shoe.quantity)
    print("\nShoe that needs restocking: ")
    print(lowest_shoe)

    choice = input("Do you want to add stock for this shoe? (yes/no): ").lower()

    if choice == "yes":
        try:
            added_qty = int(input("How many shoes would you like to add? "))
            lowest_shoe.quantity += added_qty

            update_file()

            print("\nThe stock has been successfully updated.\n")
            print(lowest_shoe)

        except ValueError:
            print("\nerror - invalid quantity entered.\n")
    else:
        print("\nNo stock was added.\n")

def search_shoe():
# A function for searching a shoe by code.
    if len(shoe_list) == 0:
        print("\nNo shoe information has been found.\n")
        return
    
    search_code = input("Enter the shoe code to search: ").upper()
    for shoe in shoe_list:
        if shoe.code == search_code:
            print(f"\nThe shoe has been found: {shoe}")
            return shoe     
    print("\nThe shoe has not been found.\n")

def value_per_item():
# A function for calculating the total value for each shoe item.
    if len(shoe_list) == 0:
        print("\nNo shoe data available.\n")
    else:
        print("\nValue per item:")
        for shoe in shoe_list:
            value = shoe.get_cost() * shoe.get_quantity()
            print(f"{shoe.product} ({shoe.code}) = {value}")
        print()

def highest_qty():
# A function for finding the shoe with the highest quantity.
    if len(shoe_list) == 0:
        print("\nNo shoe data available.\n")
        return

    # Finding the shoe with the highest quantity
    highest_shoe = max(shoe_list, key=lambda shoe: shoe.quantity)
    print("\nThis shoe is for sale:")
    print(highest_shoe)

# Main Menu
read_shoes_data()

while True:
    print("=============== Shoe Inventory Menu ===============")
    print("1. View all shoes")
    print("2. Capture a new shoe")
    print("3. Re-stock shoe")
    print("4. Search for a shoe")
    print("5. Show value per item")
    print("6. Show shoe with highest quantity")
    print("7. Exit")
    print()
    option = input("Choose your option: ")

    if option == "1":
        view_all()

    elif option == "2":
        capture_shoes()

    elif option == "3":
        re_stock()

    elif option == "4":
        search_shoe()

    elif option == "5":
        value_per_item()

    elif option == "6":
        highest_qty()

    elif option == "7":
        print("\nThank You - Goodbye.\n")
        break

    else:
        print("\ninvalid option chosen - try again or enter ''7'' to exit.\n")
