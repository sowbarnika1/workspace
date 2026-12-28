transactions = [
    {
        "transaction_id": 1001,
        "customer_id": 101,
        "amount": 5000,
        "status": "SUCCESS"
    },
    {
        "transaction_id": 1002,
        "customer_id": 102,
        "amount": 3000,
        "status": "SUCCESS"
    },
    {
        "transaction_id": 1003,
        "customer_id": 101,
        "amount": 2000,
        "status": "FAILED"
    },
    {
        "transaction_id": 1004,
        "customer_id": 103,
        "amount": 7000,
        "status": "SUCCESS"
    },
    {
        "transaction_id": 1005,
        "customer_id": 104,
        "amount": 1500,
        "status": "SUCCESS"
    }
]

Successfull_transactions= [transaction for transaction in transactions if transaction["status"]=="SUCCESS"]

print("Successfull transactions are: ",Successfull_transactions)

sum_totale = sum(transaction["amount"] for transaction in Successfull_transactions)

print("Sum of Successfull transactions is: ",sum_totale)

print("Transaction in descending order based on amount is: ",sorted(
    Successfull_transactions,
    key=lambda x:x["amount"],
    reverse=True)
    )

Customer_IDs= set([transaction["customer_id"] for transaction in Successfull_transactions])
print("Customer IDs of Successfull transactions are: ",Customer_IDs)

def generate_summery(transactions):
    Dict = {}
    Dict["Total number of transactions"] = len(transactions)
    Dict["Total number of Successfull transactions"] = len(Successfull_transactions)
    Dict["sum of Successfull transactions amount"] = sum_totale
    Dict["Customer IDs of Successfull transactions"] = len(Customer_IDs)
    print("Summary of transactions: ",Dict)
   

generate_summery(transactions)
