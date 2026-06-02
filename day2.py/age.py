age=input("what is your (90-age): ")
age=(90-int(age))
age=age*365
print(int(2.4),int(2.6))
months=int(age/30)
age=age-months*30
weeks=-int(age/7)
age=age-weeks*7
days=int(age)
print(f"you have {-weeks} weeks {months} months days {days}")