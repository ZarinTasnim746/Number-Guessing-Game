# ============================================================
# 🎮 NUMBER GUESSING GAME
# A fun game where you try to guess a randomly generated number
# ============================================================

# 'random' is a built-in Python module that helps us generate random numbers
import random


# ---------------------------------------------------------------
# DIFFICULTY SETTINGS
# This is a dictionary that stores the settings for each level.
# Each level has:
#   - name     : the display name of the level
#   - min      : the smallest possible number
#   - max      : the largest possible number
#   - attempts : how many guesses the player gets
# ---------------------------------------------------------------
DIFFICULTY_SETTINGS = {
    "1": {"name": "Easy",   "min": 1, "max": 50,  "attempts": 10},
    "2": {"name": "Medium", "min": 1, "max": 100, "attempts": 7},
    "3": {"name": "Hard",   "min": 1, "max": 200, "attempts": 5},
}


# ---------------------------------------------------------------
# FUNCTION: print_banner()
# Prints the title/header of the game when it starts
# ---------------------------------------------------------------
def print_banner():
    print("=" * 45)
    print("        🎮 NUMBER GUESSING GAME 🎮")
    print("=" * 45)


# ---------------------------------------------------------------
# FUNCTION: choose_difficulty()
# Shows the difficulty options and asks the player to pick one.
# Returns the chosen difficulty settings as a dictionary.
# ---------------------------------------------------------------
def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("  [1] Easy   — Guess 1 to 50   (10 attempts)")
    print("  [2] Medium — Guess 1 to 100  ( 7 attempts)")
    print("  [3] Hard   — Guess 1 to 200  ( 5 attempts)")

    # Keep asking until the player gives a valid choice (1, 2, or 3)
    while True:
        choice = input("\nEnter your choice (1/2/3): ").strip()  # .strip() removes extra spaces

        if choice in DIFFICULTY_SETTINGS:
            # Valid choice — return the matching settings
            return DIFFICULTY_SETTINGS[choice]

        # If the choice is not 1, 2, or 3, show an error and try again
        print("❌ Invalid choice. Please enter 1, 2, or 3.")


# ---------------------------------------------------------------
# FUNCTION: get_guess(min_val, max_val)
# Asks the player to enter a guess and validates the input.
# - Rejects empty input
# - Rejects letters or symbols (non-numbers)
# - Rejects numbers outside the allowed range
# Returns a valid integer guess.
# ---------------------------------------------------------------
def get_guess(min_val, max_val):

    # Keep asking until a valid guess is entered
    while True:
        raw = input(f"Enter your guess ({min_val}–{max_val}): ").strip()

        # Check if the input is empty
        if not raw:
            print("❌ Input cannot be empty. Please try again.")
            continue  # Go back to the top of the loop and ask again

        # Try to convert the input to an integer
        try:
            guess = int(raw)  # This will fail if the user types letters

            # Check if the number is within the valid range
            if guess < min_val or guess > max_val:
                print(f"❌ Please enter a number between {min_val} and {max_val}.")
            else:
                return guess  # Valid guess — return it

        except ValueError:
            # This runs if int() fails (e.g., user typed "abc" or "12.5")
            print("❌ Invalid input. Please enter a whole number.")


# ---------------------------------------------------------------
# FUNCTION: play_game(difficulty)
# Contains the main game logic.
# - Generates a secret random number
# - Asks the player to guess repeatedly
# - Gives hints after each guess
# - Ends when the player wins or runs out of attempts
# Returns True if the player won, False if they lost.
# ---------------------------------------------------------------
def play_game(difficulty):

    # Unpack the difficulty settings into individual variables
    min_val    = difficulty["min"]
    max_val    = difficulty["max"]
    max_tries  = difficulty["attempts"]
    level_name = difficulty["name"]

    # Generate a secret random number between min_val and max_val (inclusive)
    secret = random.randint(min_val, max_val)

    # Start the attempt counter at 0
    attempts = 0

    print(f"\n🎯 [{level_name} Mode] I'm thinking of a number between {min_val} and {max_val}.")
    print(f"   You have {max_tries} attempts. Good luck!\n")

    # Keep looping as long as the player has attempts left
    while attempts < max_tries:

        # Calculate and show how many attempts are remaining
        remaining = max_tries - attempts
        print(f"   Attempts remaining: {remaining}")

        # Get a valid guess from the player
        guess = get_guess(min_val, max_val)

        # Count this guess as one attempt
        attempts += 1

        # Check if the guess is correct
        if guess == secret:
            # 🎉 Player wins!
            print("\n" + "=" * 45)
            print(f"  🎉 Congratulations! You guessed it!")
            print(f"  The number was {secret}.")
            # 'attempt' vs 'attempts' — proper grammar for 1 vs many
            print(f"  You did it in {attempts} attempt{'s' if attempts != 1 else ''}.")
            print("=" * 45)
            return True  # Game won

        elif guess < secret:
            # Guess is too small — tell the player to go higher
            print("  📈 Too low! Try higher.\n")

        else:
            # Guess is too large — tell the player to go lower
            print("  📉 Too high! Try lower.\n")

    # If we exit the loop, the player ran out of attempts
    print("\n" + "=" * 45)
    print(f"  💀 Out of attempts! The number was {secret}.")
    print("=" * 45)
    return False  # Game lost


# ---------------------------------------------------------------
# FUNCTION: play_again()
# Asks the player if they want to play another round.
# Returns True for yes, False for no.
# ---------------------------------------------------------------
def play_again():

    # Keep asking until the player types yes or no
    while True:
        choice = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if choice in ("yes", "y"):
            return True   # Player wants to play again

        elif choice in ("no", "n"):
            return False  # Player wants to quit

        else:
            print("❌ Please type 'yes' or 'no'.")


# ---------------------------------------------------------------
# FUNCTION: main()
# The entry point of the game.
# Controls the overall game loop — keeps starting new games
# until the player decides to quit.
# ---------------------------------------------------------------
def main():

    # Show the game title
    print_banner()

    # Keep running new games until the player says no
    while True:
        difficulty = choose_difficulty()  # Ask player to pick a level
        play_game(difficulty)             # Play one full round

        # After the game ends, ask if they want to play again
        if not play_again():
            print("\n👋 Thanks for playing! Goodbye!\n")
            break  # Exit the loop and end the program


# ---------------------------------------------------------------
# This is the standard Python way to run the main function.
# It makes sure main() only runs when this file is executed
# directly — not when it's imported by another Python file.
# ---------------------------------------------------------------
if __name__ == "__main__":
    main()
