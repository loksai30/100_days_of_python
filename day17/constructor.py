class User:
    pass

user1=User()
print(user1)
user1.id="001"
user1.name="lok sai"
print(user1.name)
print(user1.id)

class User:
    pass

user1=User()
print(user1)
user1.id="001"
user1.name="lok sai"
print(user1.name)

user2=User()
user2.id="002"
user2.name="jenny"

class User:
    def __init__(self, Id, name):
        self.id=Id
        self.name=name
        self.followers=0

user1=User("001","lok sai")
print(user1.name)
print(user1.followers)

user2=User("002","jenny")
