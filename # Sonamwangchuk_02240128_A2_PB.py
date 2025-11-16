# Sonamwangchuk_02240128_A2_PB.py
import random

def guess_number_game():
    """
    Guess the Number Game
    Computer thinks of a number between 1-100, user tries to guess it.
    """
    print("\n" + "="*40)
    print("Welcome to Guess the Number Game!")
    print("I'm thinking of a number between 1 and 100...")
    print("="*40)
    
    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    
    while True:
        try:
            guess = int(input("Guess the number: "))
            attempts += 1
            
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
                
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed it in {attempts} attempts!")
                break
                
        except ValueError:
            print("Error: Please enter a valid number.")

def rock_paper_scissors_game():
    """
    Rock Paper Scissors Game
    Play against the computer with score tracking.
    """
    print("\n" + "="*40)
    print("Welcome to Rock Paper Scissors!")
    print("="*40)
    
    choices = ["rock", "paper", "scissors"]
    user_wins = 0
    computer_wins = 0
    ties = 0
    
    while True:
        print(f"\nScore - You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")
        print("\nChoose: rock, paper, or scissors (or 'quit' to exit)")
        
        user_choice = input("Your choice: ").lower()
        
        if user_choice == 'quit':
            print("\nFinal Score:")
            print(f"You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")
            if user_wins > computer_wins:
                print("You won the game!")
            elif computer_wins > user_wins:
                print("Computer won the game!")
            else:
                print("It's a tie game!")
            break
        
        if user_choice not in choices:
            print("Invalid choice. Please choose rock, paper, or scissors.")
            continue
        
        # Computer makes random choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        
        # Determine winner
        if user_choice == computer_choice:
            print("It's a tie!")
            ties += 1
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!")
            user_wins += 1
        else:
            print("Computer wins this round!")
            computer_wins += 1

def display_menu():
    """Display the games menu."""
    print("\n" + "="*50)
    print("Select a game (1-3):")
    print("1. Guess Number Game")
    print("2. Rock Paper Scissors Game")
    print("3. Exit program")
    print("="*50)

def main():
    """Main program loop for games."""
    print("Welcome to the Games Collection!")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("Enter your choice: "))
            
            if choice == 1:
                guess_number_game()
            elif choice == 2:
                rock_paper_scissors_game()
            elif choice == 3:
                print("Thank you for playing! Goodbye!")
                break
            else:
                print("Error: Please enter a number between 1 and 3.")
                
        except ValueError:
            print("Error: Please enter a valid number.")

if __name__ == "__main__":
    main()