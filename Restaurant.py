name = input("Enter name: ")
item = input("Enter item (Pizza/Burger): ")
qty = int(input("Enter quantity: "))

if item == "Pizza":
    price = 150
elif item == "Burger":
    price = 100
else:
    price = 0

total = price * qty
bill = total - (total * 0.05)

print("Name:", name)
print("Total:", total)
print("Final Bill:", bill)