# Practical Task 25 
# Task 2

# User inputs
name = input("Please enter Name: ").title()
age = int(input("Please enter Age: "))
hair_color = input("Please enter Hair Color: ").capitalize()
eye_color = input("Please enter Eye Color: ").capitalize()

# A parent class
class Adult: 
    def __init__(self, name, age, eye_color, hair_color):
    # A constructor for storing person details.
        # Class attributes
        self.name = name
        self.age = age
        self.eye_color = eye_color
        self.hair_color = hair_color

    def can_drive(self):
    # A method for showing that the person can drive.
        print(f"\n{self.name} is old enough to drive.")

# A subclass of the adult class which is child class
class Child(Adult):
    def can_drive(self): # Overriding the can_drive() method.
    # A method overriding the parent method.
        print(self.name, "is too young to drive.")

# A logic to create correct object
if age >= 18:
    person = Adult(name, age, eye_color, hair_color)
else:
    person = Child(name, age, eye_color, hair_color)

# Calling the method
person.can_drive()