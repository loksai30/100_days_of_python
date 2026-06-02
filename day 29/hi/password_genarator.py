import random

alphabets = "a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z".split(
    " ")
numbers = "0 1 2 3 4 5 6 7 8 9".split(" ")
symbols = "! @ # $ % ^ & * ( ) + _".split(" ")

# print("Welcome to pypassword generator")

# print(alphabets[1 + 2])

nr_letters = random.randint(8,10)
nr_numbers = random.randint(2,4)
nr_symbols = random.randint(2,4)

password = []
for i in range(0, nr_letters):
    password.append(alphabets[random.randint(0, 51)])

for i in range(0, nr_numbers):
    password.append(numbers[random.randint(0, 9)])

for i in range(0, nr_symbols):
    password.append(symbols[random.randint(0, 11)])

print(password)

random.shuffle(password)
# print(password)
#
x = len(password)
passw = ""
# for i in range(0, x):
#     n = random.randint(0, len(password) - 1)
#     # print(f"{password[n]}", end="")
#     passw = passw + password[n]
#     password.remove(password[n])
# print(end="\n")
passw=''.join(password)

print(passw)