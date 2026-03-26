# Task 2

# Cafe Menu items
menu = ["Coffee", "Juice", "Tea" , "Cupcake"]

# Stock values of each corresponding item on the menu.
stock = {"Coffee": 20 ,
         "Juice": 16 , 
         "Tea": 20 ,
         "Cupcake": 22
        }

# Price of each item on the menu
price = {"Coffee": 2.50,
         "Juice": 1.15,
         "Tea": 1.25,
         "Cupcake": 1.50
        }

# Calculate total stock.
total_stock = 0

# for loop to loop through the menu corresponding items & prices
for item in menu:
    item_value = (stock[item] * price[item])
    
    # Add items to total stock.
    total_stock += item_value


# Total value of stock
print(f"The total worth of the cafe stock is: R{total_stock:.2f} ")