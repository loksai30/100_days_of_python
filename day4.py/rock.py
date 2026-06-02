import random
choices=['''rockdiagram''','''paperdiagram''','''scissorsdiagram''']
input=input("enter your input rock or paper or scissors: ").lower()
computer=random.randint(-1,1)
print("computerchoice:")
print(choices[computer])
if(input=='r'):
    choice=-1
elif(input=='p'):    
    choice=0
elif(input=='s'):  
    choice=1
  
m=computer*choice
c=choice
print(f"your choice\n{choices[c]}")   
if(m>0):
    print("draw")
elif(computer==0 and choice==0):
    print("draw")
elif((computer<choice and m==0)or computer-choice==2):
    print("You win")
else:
    print("You lose")    

