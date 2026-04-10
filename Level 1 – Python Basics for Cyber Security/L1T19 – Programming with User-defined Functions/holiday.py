# Practical Task 19

# User inputs
city_flight = input("Enter the city you are flying to (Miami, Cape Town, Dubai): ")
num_nights = int(input("Enter number of nights at hotel: "))
rental_days = int(input("Enter number of days for car rental: "))

# Hotel Cost Function
def hotel_cost(num_nights):
    """This function is for calculating hotel cost"""
    price_per_night = 1000
    return num_nights * price_per_night

# Plane Cost Function
def plane_cost(city_flight):
    """This function is for calculating flight cost"""

    if city_flight.lower() == "miami":
        return 8000
    elif city_flight.lower() == "cape town":
        return 9000
    elif city_flight.lower() == "dubai":
        return 7500
    else:
        return 7000  # default price

# Cra Rental Function
def car_rental(rental_days):
    """This function is for calculating car rental cost"""
    price_per_day = 300
    return rental_days * price_per_day

# Holiday Cost Function
def holiday_cost(num_nights, city_flight, rental_days):
    """This function is for calculating total holiday cost"""
    total = hotel_cost(num_nights) + plane_cost(city_flight) + car_rental(rental_days)
    return total

# Holiday Information Display
print("\n========== Holiday Details ===========")
print(f"City: {city_flight}")
print(f"Nights at hotel: {num_nights}")
print(f"Car rental days: {rental_days}")

# Holiday Items Cost
print("\n============ Cost Details ============")
print(f"Hotel cost: R{hotel_cost(num_nights)}")
print(f"Flight cost: R{plane_cost(city_flight)}")
print(f"Car rental cost: R{car_rental(rental_days)}")

# Total Holiday Cost
print("\nTotal Holiday Cost: R", holiday_cost(num_nights, city_flight, rental_days))