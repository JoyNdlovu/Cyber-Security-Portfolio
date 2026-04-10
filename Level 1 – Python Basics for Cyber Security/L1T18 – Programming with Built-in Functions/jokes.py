# Task 2

import random

# Random joke generator.

jokes = ["How do you make holy water? You boil the hell out of it.",
         "What do you get from a pampered cow? Spoiled milk.",
         "What's a baker's favorite thing to wear? Loafers.",
         "What kind of birds stick together? Vel-crows!", 
         "Never play poker with crows,the steaks are too high",
         "How do you make a tissue dance? Put a little boogie in it."]

# Random choice to display jokes from list.
random_joke = random.choice(jokes)

print("========== Randon Joke Generator ==========")
print(random_joke)