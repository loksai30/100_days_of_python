print("Welcome")
size=input("what is the size of pizza you want: s,m,l? ")
add_pepperoni=input("Do you want peperoni:y or n? ")
extra_cheese=input("Do you want extra cheese:y or n? ")
prize=0
if size=='s':
    prize=prize+15
    if add_pepperoni=='y':
        prize+=2
        if extra_cheese=='y':
            prize+=1
elif size=='m':
    prize=prize+20
    if add_pepperoni=='y':
        prize+=3
        if extra_cheese=='y':
            prize+=1
else :
    prize =prize+25  
    if add_pepperoni=='y':
        prize+=3  
        if extra_cheese=='y':
            prize+=1
            
print(f"{prize}")            