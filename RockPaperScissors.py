import random

options = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

for round in range(1, 7):
        print(f"\n--- Round {round} ---")
        player_choice = input("Enter rock, paper, or scissors: ").lower()

        if player_choice not in options:
                print("Invalid choice. Try again.")
                continue

        computer_choice = random.choice(options)
        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        if player_choice == computer_choice:
                print("It's a tie!")

        elif (  (player_choice == "rock" and computer_choice == "scissors") or
                (player_choice == "scissors" and computer_choice == "paper") or
                (player_choice == "paper" and computer_choice == "rock")
        ):
                print("You win this round!")
                player_score += 1
        else:
                print("Computer wins this round! ")
                computer_score += 1

print("\n--- Game Over ---")
print(f"Your Score: {player_score}")
print(f"Computer Score: {computer_score}")


if player_score > computer_score:
        print(" You are the overall winner!")
elif player_score < computer_score:
        print("Computer is the overall winner!")
else:
        print(" It's a tie")







