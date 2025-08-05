# Simple Coffee Machine Program

MENU = {
    "espresso": {"water": 50, "milk": 0, "coffee": 18, "cost": 15},
    "latte": {"water": 200, "milk": 150, "coffee": 24, "cost": 25},
    "cappuccino": {"water": 250, "milk": 100, "coffee": 24, "cost": 30},
}

SIZES = {
    "small": 1.0,
    "medium": 1.5,
    "large": 2.0
}

resources = {
    "water": 1000,
    "milk": 800,
    "coffee": 500,
    "money": 0
}

def print_report():
    print("\nMachine Report:")
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ₹{resources['money']}")
    print("-" * 20)

def is_enough(drink, size):
    for item in ['water', 'milk', 'coffee']:
        required = int(MENU[drink][item] * SIZES[size])
        if resources[item] < required:
            print(f"Not enough {item}!")
            return False
    return True

def process_payment(cost):
    print(f"Please pay ₹{cost}")
    amount = int(input("Enter amount: ₹"))
    if amount < cost:
        print("Not enough money. Refunded.")
        return 0
    change = amount - cost
    if change > 0:
        print(f"Here’s your change: ₹{change}")
    return cost

def make_coffee(drink, size):
    if not is_enough(drink, size):
        return
    cost = int(MENU[drink]["cost"] * SIZES[size])
    paid = process_payment(cost)
    if paid == 0:
        return
    for item in ['water', 'milk', 'coffee']:
        resources[item] -= int(MENU[drink][item] * SIZES[size])
    resources["money"] += paid
    print(f"Here is your {size} {drink} ☕. Enjoy!\n")

def coffee_machine():
    while True:
        choice = input("What would you like? (espresso/latte/cappuccino/report/exit): ").lower()
        if choice == "exit":
            print("Goodbye!")
            break
        elif choice == "report":
            print_report()
        elif choice in MENU:
            size = input("Choose size (small/medium/large): ").lower()
            if size not in SIZES:
                print("Invalid size.")
                continue
            make_coffee(choice, size)
        else:
            print("Invalid option.")

coffee_machine()
