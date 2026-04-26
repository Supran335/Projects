import random

class GameService:
    def play(self):
        user = input("stone/paper/scissors: ").lower()
        options = ["stone", "paper", "scissors"]

        if user not in options:
            print("Invalid")
            return

        comp = random.choice(options)
        print("Computer:", comp)

        if user == comp:
            print("Draw")
        elif (user == "stone" and comp == "scissors") or \
             (user == "paper" and comp == "stone") or \
             (user == "scissors" and comp == "paper"):
            print("Win")
        else:
            print("Lose")