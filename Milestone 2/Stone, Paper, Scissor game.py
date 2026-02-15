#stone, paper, scissors game
import random   

user_score = 0
computer_score = 0
rounds = int(input("Enter the number of rounds you want to play: "))
    
for _ in range(rounds):
        user_choice = input("Enter your choice (stone, paper, scissors): ").lower()
        computer_choice = random.choice(['stone', 'paper', 'scissors'])
        print(f"Computer chose: {computer_choice}")
        
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == 'stone' and computer_choice == 'scissors') or \
             (user_choice == 'paper' and computer_choice == 'stone') or \
             (user_choice == 'scissors' and computer_choice == 'paper'):
            print("You win this round!")
            user_score += 1 
        else:
            print("Computer wins this round!")
            computer_score += 1
print(f"Final Scores - You: {user_score}, Computer: {computer_score}")
if user_score > computer_score:
    print("Congratulations! You won the game!")
elif user_score < computer_score:
    print("Computer won the game! Better luck next time.")
else:
    print("The game is a tie!")
