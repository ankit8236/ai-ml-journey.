"""
The random Module:
'random' is a built-in Python module used to generate random numbers or make random choices.

How it is used:
    import random
Common functions:
- random.randint(a, b)   -> Random integer between a and b (BOTH included)
- random.random()        -> Random float between 0.0 and 1.0
- random.choice(list)    -> Picks one random item from a list
- random.shuffle(list)   -> Randomly shuffles a list in place
"""

import random

# 1. Random integer between 1 and 100
print("Random number (1-100):", random.randint(1, 100))

# 2. Random float between 0 and 1
print("Random float (0-1):", random.random())

# 3. Pick a random item from a list
friends = ["Ankit", "Anoop", "Kanak"]
winner = random.choice(friends)
print("Random winner:", winner)

# 4. Shuffle a list randomly
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print("Shuffled list:", cards)
