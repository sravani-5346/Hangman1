import random

# List of predefined words
words = ["python", "sravani", "cse", "engineer", "machinelearning"]

# Select a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6
print("================================")
print("      WELCOME TO HANGMAN")
print("================================")

while incorrect_guesses < max_incorrect:

    # Display the word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_incorrect - incorrect_guesses)

    # Check if player has guessed the whole word
    if all(letter in guessed_letters for letter in word):
        print("\n Congratulations!")
        print("You guessed the word:", word)
        input("\nPress Enter to exit...")
        break

    # Take input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print(" Please enter only one alphabet letter.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print(" You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print(" Correct!")
    else:
        incorrect_guesses += 1
        print(" Wrong!")

# Game Over condition
if incorrect_guesses == max_incorrect:
    print("\n Game Over!")
    print("The word was:", word)
    input("\nPress Enter to exit...")
