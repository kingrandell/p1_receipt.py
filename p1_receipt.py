
customer_name = input("Enter Customer Name: ")
contact_number = input("Enter Contact Number: ")
address = input("Enter Address:")         
                
print("\nProduct 1")
product1_name = input("Enter Product 1 Name: ")
product1_price = float(input("Enter Price: "))
product1_quantity = int(input("Enter Quantity: "))
product1_amount = product1_price * product1_quantity


print("\nProduct 2")
product2_name = input("Enter Product 2 Name: ")
product2_price = float(input("Enter Price: "))
product2_quantity = int(input("Enter Quantity: "))
product2_amount = product2_price * product2_quantity


print("\nProduct 3")
product3_name = input("Enter Product 3 Name: ")
product3_price = float(input("Enter Price: "))
product3_quantity = int(input("Enter Quantity: "))
product3_amount = product3_price * product3_quantity


discount = float(input("\nEnter Discount (%): "))


subtotal = product1_amount + product2_amount + product3_amount
discount_amount = subtotal * (discount / 100)
total_amount = subtotal - discount_amount



print("              STORE RECEIPT")

print(f"Customer Name : {customer_name}")
print(f"Contact No.   : {contact_number}")
print(f"Address       : {address}")

print(f"{'Product':<15}{'Price':>8}{'Qty':>5}{'Amount':>10}")

print(f"{product1_name:<15}{product1_price:>8.2f}{product1_quantity:>5}{product1_amount:>10.2f}")

print(f"{product2_name:<15}{product2_price:>8.2f}{product2_quantity:>5}{product2_amount:>10.2f}")

print(f"{product3_name:<15}{product3_price:>8.2f}{product3_quantity:>5}{product3_amount:>10.2f}")

print(f"{'Subtotal':<28}{subtotal:>10.2f}")
print(f"{'Discount (' + str(discount) + '%)':<28}{discount_amount:>10.2f}")
print(f"{'TOTAL':<28}{total_amount:>10.2f}")

print("Thank you for your purchase!")
print("Please come again!")
