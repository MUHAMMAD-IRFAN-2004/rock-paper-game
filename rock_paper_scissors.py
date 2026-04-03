import random

def get_user_choice():
    """Get and validate user input."""
    choices = ['rock', 'paper', 'scissors']
    while True:
        user_input = input("\nEnter your choice (rock/paper/scissors): ").lower().strip()
        if user_input in choices:
            return user_input
        print("Invalid choice! Please enter rock, paper, or scissors.")

def get_computer_choice():
    """Generate random computer choice."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user, computer):
    """Determine the winner of the round."""
    if user == computer:
        return "tie"
    elif (
        (user == 'rock' and computer == 'scissors') or
        (user == 'paper' and computer == 'rock') or
        (user == 'scissors' and computer == 'paper')
    ):
        return "user"
    else:
        return "computer"

def display_result(user, computer, winner):
    """Display the round result."""
    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")
    
    if winner == "tie":
        print("🤝 It's a tie!")
    elif winner == "user":
        print("🎉 You win!")
    else:
        print("💻 Computer wins!")

def play_game():
    """Main game loop."""
    print("=" * 50)
    print("🎮 ROCK PAPER SCISSORS 🎮")
    print("=" * 50)
    
    user_score = 0
    computer_score = 0
    ties = 0
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        winner = determine_winner(user_choice, computer_choice)
        
        display_result(user_choice, computer_choice, winner)
        
        if winner == "user":
            user_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            ties += 1
        
        print(f"\n--- Scoreboard ---")
        print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
        
        play_again = input("\nPlay again? (yes/no): ").lower().strip()
        if play_again != 'yes':
            break
    
    print("\n" + "=" * 50)
    print("🏆 FINAL SCORES 🏆")
    print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
    
    if user_score > computer_score:
        print("🎊 Congratulations! You won the game!")
    elif computer_score > user_score:
        print("🤖 Computer wins the game! Better luck next time!")
    else:
        print("🤝 The game ends in a tie!")
    print("=" * 50)

if __name__ == "__main__":
    play_game()
