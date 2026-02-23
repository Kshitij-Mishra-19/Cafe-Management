menu = {
    'coffee':50,
    'cold coffee':70,
    'pizza':150,
    'burger':50,
    'pasta':70,
    'sundae':100,
}
order_total = 0
print("Welcome to our Cafe, Here's the menu")
print("Coffee: Rs50\nCold Coffee: Rs70\nPizza: Rs150\nBurger: Rs50\nPasta: Rs70\nSundae: Rs100")
item_1 = input("What do you want to order? : ").lower()
if item_1 in menu:
    print("OK")
    order_total += menu[item_1]
else:
    print("Sorry this item is not available in our cafe")
while True:
    another_item = input("Do you want to add anything else?(Yes/No) : ").lower()
    if another_item == "yes":
        item_2 = input("What do you want to add? : ").lower()
        if item_2 in menu:
             print("OK")
             order_total += menu[item_2]
        else:
            print("Sorry this item is not available in our cafe")
    elif another_item == "no":
        print("OK")
        break
print("Thank you for your order we will send it immediately")
print("Your bill is", order_total)