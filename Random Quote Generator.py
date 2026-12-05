import random

quotes = [
    "Believe in yourself and all that you are.",
    "Never give up on your dreams.",
    "Success is the sum of small efforts repeated day in and day out.",
    "Every day is a new opportunity.",
    "Dream big and work hard."
]

print("RANDOM QUOTE GENERATOR")
input("Press Enter to generate a random quote: ")

quote = random.choice(quotes)

print("\nYour Random Quote:")
print(quote)
