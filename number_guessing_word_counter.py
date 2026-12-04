import random
import string
from collections import Counter
import os
def play_game():
    secret_number=random.randint(1,100)
    attempts=0
    score=100
    max_attempts=10
    print("\n---Number Guessing Game---")
    print("Guess a number between 1 and 100")
    print("you have 10 attempts!")
    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too Low! Try again.")
                score -= 10

            elif guess > secret_number:
                print("Too High! Try again.")
                score -= 10

            else:
                print("Correct! You won!")
                break

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            print("\nGame Over!")

    if guess == secret_number:
        print("Your Score:", score)
    else:
        print("You have used all your attempts.")
        print("The correct number was:", secret_number)
        print("Your Score:", score)
    if guess == secret_number:
        return score
    else:
        return 0
def game_menu():
    best_score = 0

    while True:
        current_score = play_game()

        if current_score > best_score:
            best_score = current_score

        print("Best Score:", best_score)

        choice = input("Do you want to play again? (y/n): ").lower()

        if choice != "y":
            break
def count_words(path):
    try:
         with open(path, encoding="utf-8") as file:
             text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None
    text = text.translate(str.maketrans("", "", string.punctuation))

    words = text.split()

    return Counter(words)
def show_word_count():
    counts = count_words(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.txt"))

    if counts is not None:
        print("\n--- Word Count Results ---")
        print("Total Words:", sum(counts.values()))
        print("Unique Words:", len(counts))

        print("\nTop 10 Most Common Words:")
        for word, count in counts.most_common(10):
            print(f"{word:<15}{count:>5}")
def main():
     while True:
        print("\n===== MAIN MENU =====")
        print("1. Play the Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            game_menu()

        elif choice == "2":
            show_word_count()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()