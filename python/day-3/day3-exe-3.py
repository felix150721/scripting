coffee_bag=int(input("Enter the number of coffee bags: "))
coffee_price=float(input("Enter the price of coffee per bag: "))
if coffee_bag >= 100:
    print("You get a 20% discount.")
    discount = float(0.2 * coffee_bag * coffee_price)
elif coffee_bag >= 80:
    print("You get a 15% discount.")
    discount = float(0.15 * coffee_bag * coffee_price)
elif coffee_bag >= 50:
    print("You get a 10% discount.")
    discount = float(0.1 * coffee_bag * coffee_price)
elif coffee_bag >= 30:
    print("You get a 5% discount.")
    discount = float(0.05 * coffee_bag * coffee_price)
else:
    print("You do not get any discount.")
    discount = 0
total_price=round(coffee_bag * coffee_price - discount, 2)
print("Total price:", total_price)