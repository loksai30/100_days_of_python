 # new_dict={new_key:new_value for item in list or for (key,value) in dict.items() }

sentence="what is the speed of light"
new_dict={item:len(item) for item in sentence.split() }
print(new_dict)

new={key:value*2 for key,value in new_dict.items()}
new={"heading":sentence.split(),"values":[1,2,3,4,5,6,]}
print(new)

import pandas
data=pandas.DataFrame(new)#.to_csv("new.csv")
print(data)
for key,value in data.iterrows():
    print(value)
    print(key)

