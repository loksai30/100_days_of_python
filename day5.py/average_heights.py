students=input("enter students heights: ").split(' ')
for i in range(0,len(students)):
    students[i]=int(students[i])
    print(students[i])
total=0    
sum=0
# print(int(sum(students)/len(students)))

for i in students:
    total+=1
    sum+=i
print(sum/total)