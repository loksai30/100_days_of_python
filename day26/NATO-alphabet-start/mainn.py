name=input("Enter a word: ")
l=[]
import pandas
for name_letter in name:
    data=pandas.read_csv("nato_phonetic_alphabet.csv")
    l.append(data[data.letter==name_letter.upper()].code.item())
    # print(data[data.letter==name_letter.upper()].code)
# print(l)

dat=data.to_dict()
print(dat)
for key, item in data.iterrows():
    print(f'{key}\n{item}')

dataa={item.letter:item.code for key,item in data.iterrows()}
print(dataa)
l=[dataa[name_letter.upper()] for name_letter in name]
# print(l)