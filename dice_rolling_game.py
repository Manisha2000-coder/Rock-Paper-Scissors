#  loop
#  Ask:roll the dice?
#  if user enters y
#   generate two random numbers
#   prints them
#  if user enters n
#  prints thank you message
#  terminate
#  else
#  print invalid choice
 
import random

print("🎲 Two Player Dice Game")

while True:
    input("\nPress Enter to roll the dice...")

    player1 = random.randint(1, 6)
    player2 = random.randint(1, 6)

    print(f"Player 1 rolled: {player1}")
    print(f"Player 2 rolled: {player2}")

    if player1 > player2:
        print("🏆 Player 1 Wins!")
    elif player2 > player1:
        print("🏆 Player 2 Wins!")
    else:
        print("🤝 It's a Tie!")

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":
        print("Game Over!")
        break