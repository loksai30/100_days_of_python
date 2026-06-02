dic={
    "ramesh":"apple",
    "suresh":"banana",
    123:"ram"
}

empty={}
empty["12"]="hi"
print(empty)

print(dic)
print(dic["ramesh"])
dic["ramesh"]="987"
print(dic["ramesh"])

for word in dic:
    print("\n",word)
    print(dic[word])