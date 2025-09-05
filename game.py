import random
def generate_number():
    return random.randint(1, 10)

def get_guess():
    guess = int(input("  Enter your guess (1-10): "))
    return guess



def check_guess(secret, guess):
    if guess == secret:
        return " Correct! You win!"
    elif guess > secret:
        return "Too high! Try again."
    else:
        return "Too low! Try again."

def play_game():
    secret_number = generate_number()
    print(" Welcome to the number guessing game!")

    while True:
        guess = get_guess()
        result = check_guess(secret_number, guess)
        print(result)

        if guess == secret_number:
            break

play_game()
