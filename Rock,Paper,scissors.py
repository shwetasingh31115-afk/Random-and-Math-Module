import random
while True:
    user=input("Enter a choice (rock,paper or scissors):")
    poss=["rock","paper","scissors"]
    cpt=random.choice(poss)
    print(f"\n You chose {user},computer chose {cpt}.\n")
    if user==cpt:
        print(f"Both players selected {user}.It's a tie!")
    elif user=="rock":
        if cpt=="scissors":
            print("Rock smashes scissors!You win!")
        else:
            print("Paper covers rock!You lose.")
    elif user=="paper":
        if cpt=="rock":
            print("Paper covers Rock!You win!")
        else:
            print("Scissors cut Paper!You lose.")
    elif user=="scissors":
        if cpt=="paper":
            print("Scissors cut Paper!You win!")
        else:
            print("Rock smashes scissors!You lose.")
    play_again=input("Play again? (y/n):")
    if play_again!="y":
        break