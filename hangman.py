import random

# Step 1: Predefined list of words
word_list = ['apple', 'banana', 'grape', 'orange', 'peach']

# Step 2: Randomly choose one word
secret_word = random.choice(word_list)
guessed_letters = []  # Letters the player has guessed
tries = 6  # Total wrong guesses allowed

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {tries} wrong guesses allowed.\n")

# Step 3: Game loop
while tries > 0:
    # Show the word with guessed letters or _ for missing ones
    display_word = ''
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + ' '
        else:
            display_word += '_ '
    print("Word:", display_word.strip())

    # Step 4: Check if player has guessed the whole word
    if all(letter in guessed_letters for letter in secret_word):
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Step 5: Get player's guess
    guess = input("Enter a letter: ").lower()

    # Step 6: Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❗ Please enter a single letter.\n")
        continue

    # Step 7: Check if already guessed
    if guess in guessed_letters:
        print("❗ You already guessed that letter.\n")
        continue

    # Step 8: Add guess to guessed_letters list
    guessed_letters.append(guess)

    # Step 9: Check if guess is correct
    if guess in secret_word:
        print("✅ Good job! Correct guess.\n")
    else:
        tries -= 1
        print(f"❌ Wrong guess! You have {tries} tries left.\n")

# Step 10: If player runs out of tries
if tries == 0:
    print("💀 Game Over! The word was:", secret_word)
