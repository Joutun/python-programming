price1 = int(input("Enter the price of product 1: "))
price2 = int(input("Enter the price of product 2: "))

print("Print style 1:")
print("Product 1 costs" ,price1, "e and product 2 costs" ,price2, "e.")
print("The sum of the products is",int(price1)+int(price2),"euros.")

total_price = price1 + price2

print("Print style 2:")
print(f"Product 1 costs {price1} EUR and product 2 costs {price2} EUR.")
print(f"The total price of the products is {total_price} EUR.")
