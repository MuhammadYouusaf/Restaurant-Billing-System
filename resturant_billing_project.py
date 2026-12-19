
# RESTAURANT BILLING SYSTEM
# Using Lists, Functions and Exception Handling

import datetime

food_names = [
    "Zinger Burger",
    "Chicken Burger",
    "Pizza",
    "French Fries",
    "Cold Drink",
    "Chicken Roll"
]

food_prices = [450, 350, 1100, 250, 120, 180]

order_name = []
order_price = []
order_quantity = []


# DISPLAY MENU

def display():

    print("\n========== RESTAURANT MENU ==========")

    for i in range(len(food_names)):
        print(i+1, "\t", food_names[i], "\tRs.", food_prices[i])


# ORDER FUNCTION

def order():

    while True:

        display()

        while True:
            try:
                choice = int(input("\nWhat customer gets (0 to finish): "))
                break

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        if choice == 0:
            break

        elif 1 <= choice <= len(food_prices):

            while True:
                try:
                    quantity = int(input("Enter quantity: "))
                    break

                except ValueError:
                    print("Invalid quantity! Enter numbers only.")

            if quantity > 0:

                index = choice - 1

                order_name.append(food_names[index])
                order_price.append(food_prices[index])
                order_quantity.append(quantity)

                print("Product added successfully!")

            else:
                print("Invalid Quantity!")

        else:
            print("Invalid Choice!")


# BILL CALCULATION

def cal_bill():

    subtotal = 0

    print("\n========== CUSTOMER BILL ==========")

    print("Item\t\t\tQty\tAmount")
    print("-------------------------------------------")

    for i in range(len(order_quantity)):

        total = order_price[i] * order_quantity[i]

        print(order_name[i], "\t\t", order_quantity[i], "\tRs.", total)

        subtotal += total

    if subtotal <= 1000:
        discount = 0

    else:
        discount = subtotal * 0.10

    print("-------------------------------------------")

    print("SubTotal:\t\tRs.", subtotal)

    print("Discount:\t\tRs.", discount)

    gttax = 100

    print("GT-TAX:\t\t\tRs.", gttax)

    gtotal = (subtotal + gttax) - discount

    print("-------------------------------------------")

    print("Grand Total:\t\tRs.", round(gtotal, 2))

    return gtotal


# PAYMENT FUNCTION

def payment(ammount):

    print("\n========== PAYMENT ==========")

    print("1. Cash")
    print("2. Card")

    optionn = input("Select Payment Method: ")

    if optionn == "1":
        save = "Cash"

    elif optionn == "2":
        save = "Card"

    else:
        print("Invalid Method selected. Using Cash.")
        save = "Cash"

    while True:
        try:
            recived = float(input("Enter Amount Received: "))
            break

        except ValueError:
            print("Invalid amount! Please enter numbers only.")

    if recived >= ammount:

        print("\nPayment Successful!")

        print("Payment Method:", save)

        print("Amount Received: Rs.", recived)

        if recived > ammount:

            change = recived - ammount

            print("Change: Rs.", round(change, 2))

        print("Thank you for visiting!")

    else:

        print("Insufficient Balance!")
        rem=ammount-recived
        payment(rem)


# MAIN PROGRAM

print("\n========= WELCOME TO RESTAURANT ==============\n")

costumer = input("Enter Customer Name: ")

while True:
    try:
        no = int(input("Enter Table No: "))
        break

    except ValueError:
        print("Invalid table number! Enter numbers only.")


# CUSTOMER ORDER

order()

if len(order_name) > 0:

    print("\nCustomer:", costumer)

    print("Table No:", no)

    now = datetime.datetime.now()

    print("Date And Time:", now.strftime("%Y-%m-%d  %H-%M-%S"))

    ammount = cal_bill()

    payment(ammount)

else:

    print("NO ORDER PLACED!")
