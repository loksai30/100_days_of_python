print("Welcome to the tip calculator")
bill=float(input("What was your total bill? "))
tip_percent=int(input("what percentage of tip would you like to give?10,15,20? "))
total_bill=bill*(1+(tip_percent/100))
people=int(input("How many persons to spilt the bill:"))
print(f"each perosn should pay: ${round(total_bill/people,2)}")
s=123.456
print(s)
print("%0.2f"%s)
s=12.4
print("hooo {:.2f}".format(s))

amount=total_bill/people
amount="{:.2f}".format(amount)
print(amount ,end="")
print("hello")