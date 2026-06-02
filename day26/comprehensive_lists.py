lis=[1,2,3,4,5,6,7,8,9]
li=[]
for i in lis:
    li.append(i*2)
print(li)

# //comprehensive_lists
lis=[i**2 for i in lis]
print(lis)

lis=[i**2 for i in lis if i%2==0]
print(lis)
