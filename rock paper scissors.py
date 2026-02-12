import random

user_action=input("enter a choice(rock,paper,scissors):").lower().strip()
action=["rock","paper","scissors"]
bot_action=random.choice(action)
print(f"you chose {user_action}, computer chose {bot_action}")
if user_action==bot_action:
    print(f"both players selected {bot_action},it is a tie")
elif user_action=="rock" and bot_action=="scissors":
    print("rock breaks scissors")
    print("you win")
elif user_action=="rock" and bot_action=="paper":
    print("paper covers rock ")
    print("you lose")
elif user_action=="paper" and bot_action=="scissors":
    print("scissors cut paper")
    print("you lose")
elif user_action=="scissors" and bot_action=="paper":
    print("scissors cut paper ")
    print("you win")
elif user_action=="scissors" and bot_action=="rock":
    print("rock smashes scissors ")
    print("you lose")
elif user_action=="paper" and bot_action=="paper":
    print("Both choices were {bot_action}")
    print("you win")
else:
    print("invalid input.pls enter rock,paper,or scissors")