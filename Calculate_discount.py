def calculate_discount(price,discount):
    discounted_price=price-(price*discount/100)
    return discounted_price

price = calculate_discount(1000, 10)
print("Discounted price is: ",price)

Transaction = [100,200,300,400,500,600,700,800,900,1000]

filtered_transaction = [ amount for amount in Transaction if amount > 300]
print("Filtered transactions are: ",filtered_transaction)

sum = sum(filtered_transaction)
print("Sum of filtered transactions is: ",sum)