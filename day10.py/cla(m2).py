# debug...

global option
def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def division(n1,n2):
    return n1/n2

operations={
    '+':add,
    '-':subtract,
    '/':division,
    '*':multiply,
    }


def calculator(option):
    print(p)
    num1=int(input("enter the first number: "))
    for symbol in operations:
        print(symbol)

     
    while(option=='y'):
        operationsymbol=input("pick an operation: ")
        num2=int(input("enter the next number: "))

        function=operations[operationsymbol]
        answer=function(num1,num2)
        print(f"{num1} {operationsymbol} {num2} = {answer}")
        num1=answer
        option=input("enter 'y' if continue with answer else 'n': ")
    if (option=='n'):
        calculator()
p=90
option='y'

calculator(option)

