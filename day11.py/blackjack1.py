import random
def computerr(computerscore):
    
    if(computerscore<17):
        print(f"computer  hand:{computer}")
        print("As dealer score<17 he need to take some cards: ")
    while(computerscore<17):
        computer3=list[random.randint(0,12)]
        computer.append(computer3)
        computerscore+=computerscore
    return computerscore


list=[11,2,3,4,5,6,7,8,9,10,10,10,10]
user1=list[random.randint(0,12)]
user2=list[random.randint(0,12)]
currentscore=user1+user2
user=[user1,user2]
print(f"yourcard: {user}, current score:{currentscore}")

computer1=list[random.randint(0,12)]
computer2=list[random.randint(0,12)]
computerscore=computer1+computer2
computer=[computer1,computer2]
print(f"computer's card:{computer1}")
a=True
while(currentscore<21 and a==True):
    inpu=input("type 'y' to get another card,type'n' to pass: ")
    if(inpu=="y"):
        user3=list[random.randint(0,12)]
        user.append(user3)
        currentscore+=user3
    else:
        a=False
    print(f"yourcard: {user}, current score:{currentscore}")

print(f"computer's first card:{user1}")
print(f"your final hand:{user},final score {currentscore}")
# print(computerscore)
computerscore=computerr(computerscore)
print(f"computer final hand:{computer},final score {sum(computerscore)}")

if(currentscore<computerscore<=21):
    print("you lose")
elif(21>=currentscore>computerscore):
    print("you win")
elif(currentscore==computerscore):
    print("draw")
elif(currentscore<=21<computerscore):
    print("you win")
elif(currentscore>21>=computerscore):
    print("you lose")
elif(21<currentscore<computerscore):
    print("you lose")
elif(currentscore>computerscore>21):
    print("you win")

currentscore-=21
computerscore-=21
if(currentscore==computerscore):
    print("draw")
elif(currentscore*computerscore>0):
    if(computerscore>currentscore):
        print("you lose")
    else:
        print("you win")
elif(currentscore*computerscore<0):
    if(computerscore>currentscore):
        print("you win")
    else:
        print("you lose")
else:
    if(computerscore==0):
        print("you lose")
    else:
        print("you win")