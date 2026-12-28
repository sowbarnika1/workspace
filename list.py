transactions = [1000, 2000, 3000]

##########Enumeration of transactions##########
for i, amount in enumerate(transactions):
    print(f"Transaction {i+1}: Amount = {amount}")

###########Zip function##########

Customer_IDs = [101, 102, 103]
Customer_names = ["Arun", "Priya", "Kumar"]
customer_zip= zip(Customer_IDs, Customer_names)

for customer_id, customer_name in customer_zip:
    dict = {"Customer ID": customer_id, "Customer Name": customer_name}
    print(dict)

##########Sort function##########
print("Sorted transactions in ascending order: ", sorted(transactions))
print("Sorted transactions in descending order: ", sorted(transactions, reverse=True))