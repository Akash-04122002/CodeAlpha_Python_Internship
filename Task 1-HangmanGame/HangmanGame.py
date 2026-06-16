import random

words = ["python", "apple", "google", "laptop", "internship"]

word = random.choice(words)
guessed = set()
attempts = 6

print("🎮 Welcome to Hangman Game")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print(" Congratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.add(guess)

    if guess in word:
        print("✅ Correct!")
    else:
        attempts -= 1
        print(f"❌ Wrong Guess! Attempts Left: {attempts}")

if attempts == 0:
    print(f"\n Game Over! The word was '{word}'")