import random
word_list = ["python", "coding", "program", "developer", "hangman"]

chosen_word = random.choice(word_list)
word_length = len(chosen_word)

# Game variables
display = ["_"] * word_length
guessed_letters = []
lives = 6

print("🎯 Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Game loop
while lives > 0 and "_" in display:
    print("Word:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check guessed letter
    if guess in chosen_word:
        for i in range(word_length):
            if chosen_word[i] == guess:
                display[i] = guess
        print("✅ Correct guess!\n")
    else:
        lives -= 1
        print(f"❌ Wrong guess! Lives left: {lives}\n")

# Result
if "_" not in display:
    print("🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("💀 Game Over! The word was:", chosen_word)