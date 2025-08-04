secret = 7
attempts = 3

for attempt in range(1, attempts + 1):
    guess = int(input(f"Attempt {attempt}: Guess the secret number: "))
    if guess == secret:
        print("You guessed it! 🎉")
        break
else:
    print("Sorry, you’ve used all attempts. The number was", secret)
