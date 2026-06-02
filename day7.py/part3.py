import random
wordlist=["camel","beekeeper","clothes"]


chosen_word=random.choice(wordlist)
print(chosen_word)
length=len(chosen_word)
blank=[]
for i in range(0,len(chosen_word)):
    blank+='_'


while('_' in blank):
    # wordlist[random.randint(0,2)]
    guess=input("Guess the letter: ").lower()

    i=0
    for word in chosen_word:
        if(guess==word):
            # print("True")
            blank[i]=guess
        # else:
            #print("False")
        i+=1
    print(blank)    

print("you win")