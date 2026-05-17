import random

print("\n------ NUMBER GUESSING GAME ------")

best_score = None
play_again = True

while play_again:
    print("\nSelect Difficulty:")
    print(" 1. Easy (1 - 50) ")
    print(" 2. Medium (1 - 100) ")
    print(" 3. Hard (1 - 500) ")
    print(" 4. Extreme (1 - 1000) ")

    while True:
        choice = input("Enter 1, 2, 3 or 4: ").strip()
        if choice == "1":
            low, high = 1, 50
            break
        elif choice == "2":
            low, high = 1, 100
            break
        elif choice == "3":
            low, high = 1, 500
            break
        elif choice == "4":
            low, high = 1, 1000
            break
        else:
            print("INVALID!....Enter 1, 2, 3 or 4.")

    num = random.randint(low, high)
    attempts = 0

    print(f"\nI have picked a number between {low} and {high}. Good luck!\n")

    while True:
        guess = input(f"Your guess ({low}-{high}): ").strip()

        if not guess.lstrip("-").isdigit():
            print("Please enter a valid number.\n")
            continue

        guess = int(guess)
        attempts+= 1

        if guess < low or guess > high:
            print(f"Out of range! Guess between {low} and {high}.\n")
        elif guess < num:
            print("TOO LOW! Go Higher.\n")
        elif guess > num:
            print("TOO HIGH! Go Lower.\n")
        else:
            print(f"\nCorrect! You got it in {attempts} attempts.")
            break

    if best_score is None or attempts < best_score:
        best_score = attempts
        print(" New best score!\n")
    else:
        print(f"Your best score is still {best_score} attempts.\n")

    again = input("Play again? (y / n): ").strip().lower()
    if again != "y":
        play_again = False

print(f"\nThanks for playing! Final best : {best_score} attempts.")