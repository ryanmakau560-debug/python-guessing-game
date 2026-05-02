import random

def save_score(name, score):
    with open("highscores.txt", "a") as file:
        file.write(f"{name}: {score} attempts\n")

def get_hint(number):
    if number % 2 == 0:
        return "Hint: The number is even."
    else:
        return "Hint: The number is odd."

def play_game():
    print("--- Welcome to the Number Guessing Game! ---")
    number_to_guess = random.randint(1, 100)
    
    # Difficulty selection
    print("Select Difficulty: Easy (10), Medium (7), Hard (5)")
    choice = input("Enter difficulty: ").lower()
    
    if choice == "hard":
        attempts = 5
    elif choice == "medium":
        attempts = 7
    else:
        attempts = 10
        
    print(f"I'm thinking of a number between 1 and 100. You have {attempts} tries!")

    count = 0
    while count < attempts:
        try:
            guess = int(input(f"\nAttempt {count + 1}/{attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        count += 1
        
        if guess < number_to_guess:
            print("Too Low!")
        elif guess > number_to_guess:
            print("Too High!")
        else:
            print(f"Correct! You found it in {count} tries.")
            name = input("Enter your name for the leaderboard: ")
            save_score(name, count)
            return

        # Hint Extension: Give hint after 3 wrong tries
        if count == 3:
            print(get_hint(number_to_guess))
            
        print(f"Guesses remaining: {attempts - count}")

    print(f"\nGame Over! The number was {number_to_guess}.")

if __name__ == "__main__":
    play_game()