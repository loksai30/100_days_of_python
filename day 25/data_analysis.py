import pandas
file=pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
data=file["Primary Fur Color"]
print(len(data))
lis={"name":["Gray","Cinnamon","Black"],"count":[0,0,0]
     }
j=0
for i in lis["name"]:
    color=file[data==i]
    lis["count"][j]=len(color["Primary Fur Color"])
    j=j+1
print(lis)

pandas.DataFrame(lis).to_csv("squirrel-data.csv")