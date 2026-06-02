a=input("enter the scores: ")
scores=list(map(int,a.split(" ")))
# for i in range(0,len(scores)):
#     scores[i]=int(scores[i])


print(min(scores))
print(max(scores))

print(scores[2+1])
highest=0
for score in scores:
    if(score>highest):
        highest=score

print(highest)
