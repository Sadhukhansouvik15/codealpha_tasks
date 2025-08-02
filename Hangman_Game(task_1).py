import random
words = ['apple', 'train', 'house', 'pizza', 'water']
word = random.choice(words)
word_letters = list(word)
guessed_letters = []
incorrect_guesses = 0
max_wrong = 6
print("Welcome to Hangman!")
print("Guess the word! You have 6 incorrect guesses.")
while incorrect_guesses < max_wrong:
    display_word = [letter if letter in guessed_letters else '_' for letter in word]
    print("\nCurrent word: ", ' '.join(display_word))
    print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
    if all(letter in guessed_letters for letter in word_letters):
        print(f"Congratulations! You guessed the word: {word}")
        break
    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please guess a single letter (a-z).")
        continue
    if guess in guessed_letters:
        print("You've already guessed that letter.")
        continue
    guessed_letters.append(guess)
    if guess in word_letters:
        print("Good guess!")
    else:
        incorrect_guesses += 1
        print(f"Wrong! You have {max_wrong - incorrect_guesses} guesses left.")
if incorrect_guesses == max_wrong:
    print("\nGame Over! The word was:", word)
