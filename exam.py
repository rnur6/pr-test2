# midterm exam - burger builder app
# student: Ridwan Nur

print("welcome to burgers to go! build your own burger!")

# topping options with prices
toppings = {
    "cheese": 1.00,
    "lettuce": 0.50,
    "tomato": 0.50,
    "onion": 0.50,
    "bacon": 1.50,
    "pickles": 0.50,
    "jalapenos": 0.75
}

BURGER_BASE = 10.30  # regular burger price

# show toppings in a list
def display_toppings(toppings_dict):
    keys = list(toppings_dict.keys())
    for i in range(len(keys)):
        topping = keys[i]
        price = toppings_dict[topping]
        print(str(i + 1) + ". " + topping + " - $" + str(price))
    return keys

# get number choice
def get_number_choice(max_num):
    while True:
        try:
            choice = int(input("enter the number of your choice: "))
            if 1 <= choice <= max_num:
                return choice
            else:
                print("not a valid number.")
        except:
            print("please enter a number.")

# ask how many burgers
while True:
    try:
        num_burgers = int(input("\nhow many burgers do you want to order? "))
        if num_burgers > 0:
            break
        else:
            print("enter at least 1 burger.")
    except:
        print("please enter a number.")

orders = []  # store each burger toppings

# build each burger
for i in range(num_burgers):
    print(f"\n--- burger {i + 1} ---")
    chosen = []
    topping_list = display_toppings(toppings)
    print("choose toppings one by one. type 'done' when you're finished.")

    while True:
        choice = input("topping number or 'done': ").lower()
        if choice == "done":
            break
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(topping_list):
                topping = topping_list[num - 1]
                if topping not in chosen:
                    chosen.append(topping)
                else:
                    print("you already picked that.")
            else:
                print("invalid topping number.")
        else:
            print("type a number or 'done'.")

    orders.append(chosen)

# print receipt
print("\n--- receipt ---")
total = 0

for i in range(len(orders)):
    print(f"\nburger {i + 1}: ${BURGER_BASE:.2f}")
    topping_total = 0
    if len(orders[i]) == 0:
        print("- no toppings - $0.00")
    else:
        for t in orders[i]:
            price = toppings[t]
            print(f"- {t} - ${price:.2f}")
            topping_total += price
    subtotal = BURGER_BASE + topping_total
    print(f"subtotal: ${subtotal:.2f}")
    total += subtotal

print("\n------------------------")
print(f"total: ${total:.2f}")
print("thank you for ordering from burgers to go")
