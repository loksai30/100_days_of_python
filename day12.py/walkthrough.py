def tryy(chances):
    import random
    number=random.randint(1,100)
    guess=0
    print(chances)
    while(chances>0 and guess!=number):
        print(f"you have {chances} attempts remaining to guess the number.")
        guess=int(input("make a guess: "))
        if(guess>number):
            print("too high")
        elif(guess<number):
            print("too low")
        chances-=1
    if(guess==number):
        print("you won")
    else:
        print("out of chances!,you lose")

print("welcome to the number guessing game!")
print("I am thinking of a number between 1 to 100.")
difficulty=input("Choose the difficulty. Type 'easy' or 'hard': ")

if(difficulty=='easy'):
    tryy(10)
elif(difficulty=='hard'):
    tryy(5)
