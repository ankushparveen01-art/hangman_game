import random

def hangman():
    words = ["python", "computer", "programming", "developer", "keyboard"]
    word = random.choice(words)

    guessed_letters = []
    attempts = 6

    print("===== HANGMAN GAME =====")

    while attempts > 0:
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)

        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct Guess!")
        else:
            attempts -= 1
            print("Wrong Guess!")
            print("Attempts Left:", attempts)

    else:
        print("\n💀 Game Over!")
        print("The word was:", word)

while True:
    hangman()

    choice = input("\nDo you want to play again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing!")
        break