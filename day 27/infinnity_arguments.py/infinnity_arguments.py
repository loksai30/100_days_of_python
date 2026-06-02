def sum(*args):
    sum=0
    for i in args:
        sum=sum+i
    return(sum)
print(sum(1,2,3,4))

def calculate(**kwargs):
    print(kwargs)

calculate(sum=0,multiply=9)

class car:
    def __init__(self,**kwargs):
        self.name=kwargs.get('name')
        self.price=kwargs.get('price')

car=car(name='BMW')
print(car.name,car.price)