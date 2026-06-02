# file=open("weather-data.csv","r")
# data=file.readlines()
# print(data)
#
# import csv
#
# file=open("weather-data.csv","r")
# data=csv.reader(file)
# print(data)
# temperatures=[]
# i=0
# for row in data:
#     print(row)
#     if i>0 :
#         temperatures.append(row[1])
#     i+=1
# print(temperatures)


import pandas
data=pandas.read_csv('weather-data.csv')
print(data)
# column
print(data['temp'])

# into dictionaries
print(data.to_dict())
print(data['temp'].to_list())
series=data['temp']

# mean value
print(data['temp'].mean())
print(series.mean())
print(data.temp)

# rows
print(data[data.day =="Monday"])
print(data[data.temp==data.temp.max()])

# vale at some place
monday=data[data.day =="Monday"]
print((int(monday.temp)*9/5)+32)

dict={
    "name":["lok","sai","nadh"],
    "score":[1,2,3]
}

pandas.DataFrame(dict).to_csv('weather-daa.csv')