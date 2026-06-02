class User:
    def __init__(self, Id, name):
        self.id=Id
        self.name=name
        self.followers=0
        self.following=0
    def follow(self,user):
        self.following+=1
        user.followers+=1

user1=User("001","lok sai")
print(user1.name)
user2=User("002","jenny")
user1.follow(user2)
print(user1.following)
print(user2.followers)