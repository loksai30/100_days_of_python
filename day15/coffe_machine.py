MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
            "milk":0,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

choose=input("what would you like? (espresso, latte, cappuccino): ")
coins={"quarters":0.25,"dimes":0.1,"nickles":0.05,"pennies":0.01}
if choose== "espresso" or choose== "latte" or choose== "cappuccino":
    water=MENU[choose]["ingredients"]["water"]
    milk=MENU[choose]["ingredients"]["milk"]
    coffee=MENU[choose]["ingredients"]["coffee"]
    if resources ["water"] < water or resources ["milk"] < milk or resources ["coffee"] < coffee:
        print("sorry, you don't have enough milk, try again later")
    else:

        total=0
        print("please insert the coins: ")
        for coin in coins:
            coins[coin] = int(input(f"How many {coin}?: "))*coins[coin]
            total+=coins[coin]
        if total<MENU[choose]["cost"]:
            print("sorry, you don't have enough money, try again later: money refunded.")
        elif total>=MENU[choose]["cost"]:
            print(f"here is {round((total-MENU[choose]["cost"]),2)} change.")
            print(f"Here is your {choose} ☕! enjoy")
            resources["water"] -= water
            resources["milk"] -= milk
            resources["coffee"] -= coffee

elif choose == "Report":
    water=resources["water"]
    milk=resources["milk"]
    coffee=resources["coffee"]
    print(f"water: {water}")
    print(f"milk: {milk}")
    print(f"coffee: {coffee}")