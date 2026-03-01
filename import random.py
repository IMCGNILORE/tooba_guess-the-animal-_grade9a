import random

animals = {
    "cat": "It says meow and like milk ",
    "dog": "I bark and wag my tail ",
    "cow": "I gave you milk and says moo",
    "elephant": "I am big and have a trunk",
    "lion": "I am the king of the jungle and says roars "
}

print("Welcome to Guess the Animal!")

while True:
    animal = random.choice(list(animals.keys()))
    print("\nHint:", animals[animal])
    guess = input("Guess the animal: ").lower()
    
    if guess == animal:
        print("Correct! ")
    else:
        print("Oops! It was", animal)
    
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing! ")
        break