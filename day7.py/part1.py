import random
wordlist=["camel","beekeeper","clothes"]

chosen_word=random.choice(wordlist)
print(chosen_word)

guess=input("Guess the letter: ").lower()

i=0
for word in chosen_word:
    if(guess==word):
        print("True") 
    else:
        print("False")
    i+=1
   