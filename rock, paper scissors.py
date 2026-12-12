import random
while True:
    uaction=input("enter a choice from rock paper scissors:")
    L=["rock", "paper", "scissors"]
    caction=random.choice(L)
    print("\nyou chose", uaction, " and computer chose", caction,".\n")
    if uaction==caction:
        print(f"both players chose {uaction}, its a tie!!")
    elif uaction=="rock":
        if caction=="scissors":
            print("rock smashes scissors!you win!!")
        else:
            print("paper covers rock! you lose!!")
    elif uaction=="paper":
        if caction=="rock":
            print("paper covers rock!you win!!")
        else:
            print("scissors cuts paper! you lose!!")
    elif uaction=="scissors":
        if caction=="paper":
            print("scissors cuts paper!you win!!")
        else:
            print("rock smashes scissors! you lose!!")
    again=input("play again? (y/n):")
    if again!="y":
        break