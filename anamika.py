import random

def generate_code():
    """Generates a secret 4-digit code with unique digits."""
    digits = list('0123456789')
    random.shuffle(digits)
    # Ensure the code is 4 digits long
    return "".join(digits[:4])

def check_guess(secret_code, guess):
    """
    Checks the user's guess against the secret code.
    Returns the number of 'hits' (correct digit, correct position) and 
    'misses' (correct digit, wrong position).
    """
    hits = 0  # Correct digit AND correct position
    misses = 0 # Correct digit, but wrong position

    # 1. Check for hits
    for i in range(len(secret_code)):
        if secret_code[i] == guess[i]:
            hits += 1

    # 2. Check for misses
    for char in guess:
        # Check if the digit is in the secret code
        if char in secret_code:
            # Check if this digit is a 'hit' (i.e., not a miss)
            # This is a simpler way to count correct digits, then subtract hits
            pass 

    # A more concise way to get total correct digits (hits + misses) and then subtract hits.
    total_correct_digits = sum(1 for char in guess if char in secret_code)
    
    # Misses = (Total correct digits) - (Hits)
    misses = total_correct_digits - hits
    
    return hits, misses

def play_game():
    """Main function to run the number guessing game."""
    print("✨ Welcome to the 4-Digit Number Guessing Game! ✨")
    print("I've generated a secret 4-digit code with unique digits.")
    print("You need to guess it!")
    print("For each guess, I'll tell you:")
    print("- **Hits**: Correct digit in the **correct** position.")
    print("- **Misses**: Correct digit in the **wrong** position.")
    print("-" * 30)

    secret_code = generate_code()
    attempts = 0

    while True:
        guess = input("Enter your 4-digit guess: ")
        
        # Input validation
        if len(guess) != 4 or not guess.isdigit():
            print("❌ Invalid input. Please enter exactly 4 digits.")
            continue

        attempts += 1
        hits, misses = check_guess(secret_code, guess)

        if hits == 4:
            print(f"\n🎉 **Congratulations!** You cracked the code **{secret_code}** in **{attempts}** attempts!")
            break
        else:
            print(f"Result: **{hits} Hits** and **{misses} Misses**.")
            print("-" * 30)

if __name__ == "__main__":
    play_game()