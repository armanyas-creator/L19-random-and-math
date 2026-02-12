import random

playing = True
num=random.randint(1,10)
print("i will generate a number from 1 to 10,and you will guess the number 1 digit at a time")
print("The game ends when u get the right number")
while playing:
    guess=int(input("enter the guess: "))
    if num == guess:
        print("you win the game")
        print("the num was",num)
        break
    else:
        print("your guess isnt right.Try again")