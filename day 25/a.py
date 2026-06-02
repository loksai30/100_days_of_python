file=open("weather-data.csv")
import pandas
import csv
data=csv.reader(file)

for rows in data:
    print(rows)

data=pandas.read_csv("weather-data.csv")
print(data)

print(data[data.temp==14])



