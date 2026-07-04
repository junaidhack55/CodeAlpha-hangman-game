


import random

# 5 predefined words
words = ["apple", "tiger", "house", "water", "pizza"]

# Choose a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("Welcome to Hangman!")

while incorrect_guesses < max_incorrect_guesses:

    # Show current progress
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Incorrect guesses remaining:", max_incorrect_guesses - incorrect_guesses)

    # Check for win
    if display_word == word:
        print("Congratulations! You guessed the word!")
        break

    # Get user input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("Correct!")
    else:
        print("Incorrect!")
        incorrect_guesses += 1

# Check for loss
if incorrect_guesses == max_incorrect_guesses:
    print("\nGame Over!")
    print("The word was:", word)
