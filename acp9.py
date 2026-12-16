print("=======Grocery Billing Queue=======\n")
low=0
medium=0
high=0
customer_served=0
total=0
billing=True
while billing:
    name=input("Enter customer's name: ")
    item_count=int(input("Hello! How many items are you buying ? : "))
    if item_count<=0:
        print("Invalid number, please enter a number greater than 0.\n")
        continue
    customer_total=0
    item_number=1
    
    while item_number<=item_count:
        item_name=input(f"\nEnter name for item {item_number}:")
        price=int(input("Enter the price: "))
        quantity=int(input("Enter quantity: "))
        if price<=0 or quantity<=0:
            print("Invalid price or quantity, please try again: ")
            continue
        item_total = price * quantity
        print(f"  {item_name}: {quantity} x {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low += quantity
        elif price <= 100:
            medium += quantity
        else:
            high += quantity

        item_number += 1
    customer_served += 1
    total += customer_total

    print(f"\nTotal bill for {name}: {customer_total}")
    print("Billing complete!\n")

    again = input("Next customer? (yes/no): ")

    if again != "yes":
        billing = False

    print("\n=== Grocery Category Report ===")

    for slot in range(1, 4):
        if slot == 1:
            label, total = "Low price items", low
        elif slot == 2:
            label, total = "Medium price items", medium
        else:
            label, total = "High price items", high

        if total > 0:
            print(f"  {label}: {total} ", end="")

            for item in range(total):
                print("*", end="")

            print()




    