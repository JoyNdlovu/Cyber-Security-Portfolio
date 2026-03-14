# Task 2

print("Enter 3 Products")
product_1 = input("Enter Product 1: ")
product_2 = input("Enter Product 2: ")
product_3 = input("Enter Product 3: ")

print(" ")

price_1 = float(input(f"Enter Price for {product_1}: R"))
price_2 = float(input(f"Enter price for {product_2}: R"))
price_3 = float(input(f"Enter price for {product_3}: R"))

print(" ")

sum = price_1+price_2+price_3
average = sum/3

print(f"The Total of {product_1}, {product_2}, {product_3} is R{sum:.2f} and the average price of the items is R{average:.2f}") 
