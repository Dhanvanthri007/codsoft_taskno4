import random

print("🎉 Welcome to the Rock, Paper, Scissors Showdown!")
print("Ready to test your luck and skill against the computer? 😎 Let's go!")

user_score = 0
computer_score = 0
round_number = 1

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (
        (user == 'rock' and computer == 'scissors') or
        (user == 'scissors' and computer == 'paper') or
        (user == 'paper' and computer == 'rock')
    ):
        return "user"
    else:
        return "computer"

while True:
    print(f"\n🎯 Round {round_number} — Let the battle begin!")
    print("Choose your weapon:")
    print("🪨 Rock\n📄 Paper\n✂ Scissors")

    user_choice = input("👉 What's your pick? ").strip().lower()

    if user_choice not in ['rock', 'paper', 'scissors']:
        print(f"😅 Hmm, '{user_choice}' isn't one of the options. Try typing rock, paper, or scissors.")
        continue

    computer_choice = get_computer_choice()
    print(f"\n🤖 The computer throws down: {computer_choice.upper()}!")

    winner = determine_winner(user_choice, computer_choice)

    if winner == "tie":
        print("🤝 It's a tie! Great minds think alike.")
    elif winner == "user":
        print("🎉 Boom! You win this round. That was slick.")
        user_score += 1
    else:
        print("💻 Oof! The computer takes this one. But hey, it's not over yet!")
        computer_score += 1

    print(f"\n📊 Scoreboard:\n🧍 You: {user_score} | 🤖 Computer: {computer_score}")

    play_again = input("\n🔁 Wanna go another round? (yes/no): ").strip().lower()
    if play_again != 'yes':
        print("\n🏁 Game over! Let's tally up the final score...")
        print(f"🎯 Final Score — You: {user_score} | Computer: {computer_score}")

        if user_score > computer_score:
            print("🏆 Woohoo! You're the ultimate champion!")
        elif user_score < computer_score:
            print("🤖 The computer wins this time. But don't worry, rematch anytime!")
        else:
            print("🤝 It's a draw! You both played like pros.")

        print("\n👋 Thanks for playing! Come back soon for another showdown.")
        break

    round_number += 1