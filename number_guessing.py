import random

print("🎮 Welcome to the Number Guessing Game!")

# Computer chooses a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

while True:
    # Take user input
    guess = int(input("Enter your guess (1-100): "))
    
    attempts += 1

    # Check the guess
    if guess < secret_number:
        print("📉 Too low! Try again.")
    
    elif guess > secret_number:
        print("📈 Too high! Try again.")
    
    else:
        print("🎉 Congratulations! You guessed the number correctly.")
        print(f"✅ The number was {secret_number}")
        print(f"📊 Total attempts: {attempts}")
        break