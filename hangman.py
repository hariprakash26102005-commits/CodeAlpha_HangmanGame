import random

words = ["python", "apple", "orange", "computer", "laptop"]

word = random.choice(words)

guessed = []

attempts = 6

print("=== Hangman Game ===")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print(display)

    if "_" not in display:
        print("You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess not in word:
        attempts -= 1
        print("Wrong Guess")
        print("Attempts Left:", attempts)

if attempts == 0:
    print("Game Over")
    print("Word was:", word)