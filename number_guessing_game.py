import random

def play_game():
    secret_number = random.randint(1, 20)
    attempts = 0
    max_attempts = 5

    print("\nWelcome to the Number Guessing Game!")
    print("Guess a number between 1 and 20.")
    print("You have only 5 attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 20:
                print("Please enter a number between 1 and 20.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Congratulations! You guessed correctly!")
                print("Number of attempts:", attempts)
                break

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("Too low! Try again.")

        except ValueError:
            print("Invalid input! Enter a whole number.")

    else:
        print("Game over! You have used all 5 attempts.")
        print("The secret number was:", secret_number)


def main():
    while True:
        play_game()

        choice = input("\nDo you want to play again? (yes/no): ")

        if choice.lower() != "yes":
            print("Thank you for playing!")
            break


main()
