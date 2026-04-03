import random
from collections import Counter


class LearningAI:
    """AI that learns user patterns using basic probability."""

    def __init__(self):
        self.user_history = []
        self.pattern_length = 3

    def record_user_choice(self, choice):
        """Record user's choice for pattern analysis."""
        self.user_history.append(choice)

    def predict_user_choice(self):
        """Predict user's next choice based on patterns."""
        if len(self.user_history) < self.pattern_length:
            return None

        recent_pattern = self.user_history[-self.pattern_length :]

        # Find all occurrences of this pattern
        matching_indices = []
        for i in range(len(self.user_history) - self.pattern_length):
            if self.user_history[i : i + self.pattern_length] == recent_pattern:
                matching_indices.append(i + self.pattern_length)

        if not matching_indices:
            return None

        # Get choices that followed this pattern
        following_choices = [
            self.user_history[i] for i in matching_indices if i < len(self.user_history)
        ]

        if not following_choices:
            return None

        # Return the most common following choice
        return Counter(following_choices).most_common(1)[0][0]

    def get_choice(self):
        """Generate AI choice based on prediction or randomly."""
        choices = ["rock", "paper", "scissors"]

        predicted = self.predict_user_choice()

        if predicted:
            # Counter the predicted choice
            counter_map = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
            return counter_map[predicted]
        else:
            # Random choice if not enough data
            return random.choice(choices)

    def get_confidence(self):
        """Get AI's confidence level based on data collected."""
        if len(self.user_history) < 3:
            return "Learning..."
        elif len(self.user_history) < 10:
            return "Gathering data"
        else:
            return "Analyzing patterns"


def get_user_choice():
    """Get and validate user input."""
    choices = ["rock", "paper", "scissors"]
    while True:
        user_input = (
            input("\nEnter your choice (rock/paper/scissors): ").lower().strip()
        )
        if user_input in choices:
            return user_input
        print("Invalid choice! Please enter rock, paper, or scissors.")


def determine_winner(user, computer):
    """Determine the winner of the round."""
    if user == computer:
        return "tie"
    elif (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        return "user"
    else:
        return "computer"


def display_result(user, computer, winner, ai_confidence):
    """Display the round result with AI info."""
    print(f"\nYou chose: {user}")
    print(f"AI chose: {computer}")
    print(f"AI Status: {ai_confidence} (games played: {len(ai.user_history)})")

    if winner == "tie":
        print("🤝 It's a tie!")
    elif winner == "user":
        print("🎉 You win!")
    else:
        print("💻 AI wins!")


def play_game():
    """Main game loop with learning AI."""
    print("=" * 60)
    print("🎮 ROCK PAPER SCISSORS - LEARNING AI EDITION 🎮")
    print("=" * 60)
    print("\nThe AI will learn your patterns as you play!")
    print("Try to outsmart it by changing your strategy!")

    global ai
    ai = LearningAI()

    user_score = 0
    ai_score = 0
    ties = 0

    while True:
        user_choice = get_user_choice()
        ai.record_user_choice(user_choice)

        ai_choice = ai.get_choice()
        winner = determine_winner(user_choice, ai_choice)
        ai_confidence = ai.get_confidence()

        display_result(user_choice, ai_choice, winner, ai_confidence)

        if winner == "user":
            user_score += 1
        elif winner == "computer":
            ai_score += 1
        else:
            ties += 1

        print(f"\n--- Scoreboard ---")
        print(f"You: {user_score} | AI: {ai_score} | Ties: {ties}")

        play_again = input("\nPlay again? (yes/no): ").lower().strip()
        if play_again != "yes":
            break

    print("\n" + "=" * 60)
    print("🏆 FINAL SCORES 🏆")
    print(f"You: {user_score} | AI: {ai_score} | Ties: {ties}")

    if user_score > ai_score:
        print("🎊 Congratulations! You outsmarted the AI!")
    elif ai_score > user_score:
        print("🤖 The AI learned your patterns and won!")
    else:
        print("🤝 The game ends in a tie!")

    print("\n💡 Tip: Try varying your choices to confuse the AI!")
    print("=" * 60)


if __name__ == "__main__":
    play_game()
    play_game()
