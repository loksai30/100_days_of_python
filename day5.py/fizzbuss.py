for i in range(1,101):
    if(i%3==0 and i%5==0):
        print("fizzbuzz")
    elif(i%3==0):
        print("fizz")    
    elif(i%5==0):
        print("buzz")    
    else :
        print(f"{i}")   
int=input('hi')
if(int=='yes'):
    import os
    os.system('clear')
