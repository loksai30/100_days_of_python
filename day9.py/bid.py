import os
dictionaries={}
stillthere='yes'
while(stillthere=='yes'):
    os.system('clear')
    name=input("enter your name: ")
    bid=int(input("enter your bid: "))
    stillthere=input("enter yes if someone is still there for bidding else no: " )
    dictionaries[name]=bid

    

highest=0

for name in dictionaries:
    if(dictionaries[name]>highest):
        highest=dictionaries[name]
        highestbider=name
    print(highestbider)    

print(f"{highestbider} has bidded {highest} and is the winner")