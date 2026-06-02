# from python import clear
from hangman import HANGMANPICS

import random
wordlist=["camel","beekeeper","clothes"]


chosen_word=random.choice(wordlist)
print(chosen_word)
length=len(chosen_word)
blank=[]
for i in range(0,len(chosen_word)):
    blank+='_'


nooflives=6
# count=0
while('_' in blank and nooflives>0):
    # wordlist[random.randint(0,2)]
    guess=input("Guess the letter: ").lower()
    
    i=0
    atleast_1match=0
    for word in chosen_word:
        if(guess==word):
            # print("True")
            blank[i]=guess
            atleast_1match+=1
        # else:
            #print("False")
        i+=1 
    print(blank)  
    if(atleast_1match==0):
        print(HANGMANPICS[6-nooflives])
        nooflives-=1  
        

if(nooflives>0):
    print("you win")
else:
    print("game over \nyou lose")