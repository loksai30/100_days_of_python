import logo,data,random,os

def morefollowers(aorb,ran2):
    if aorb== 'A' and ran1['follower_count']>ran2['follower_count']:
        return True
    elif aorb== 'B' and ran1['follower_count']<ran2['follower_count']:
        return True
    elif aorb== 'A'or  aorb== 'B':
        return False
    return None


def compare(currentscore, rank1):
    ran2=random.choice(data.data)
    print(f"Compare A: {rank1['name']}, a {rank1['description']}, from  {rank1['country']}")
    print(logo.vs)
    print(f"Against B: {ran2['name']}, a {ran2['description']}, from  {ran2['country']}")
    aorb=input("Who has more followers? Type 'A' or 'B': ")
    os.system('clear')
    print(logo.logo)
    if morefollowers(aorb, ran2):
        currentscore+=1
        print(f"you are right! Current score: {currentscore}")
        compare(currentscore, rank1)
    else:
        print(f"sorry that's wrong.final score: {currentscore}")


print(logo.logo)
ran1=random.choice(data.data)
compare(0,ran1)

