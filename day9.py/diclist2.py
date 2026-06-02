travel_log=[
    {     
     "country":"france",
     "placesvisited":["france","lille","dijon"],
     "nooftimesviesited":2,
    },
    {
        "country":"germany",
        "visits":5,
        "cities":["berlin","hamburg"],
    },
    ]
def addnewcountry(country,visits,places):
    travel_log.append({"country":country,"visits":visits,"cities":places})

addnewcountry("russia",2,["moscow","saint petersburg"])
print(travel_log)