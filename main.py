import os   
import json

file_path=os.path.join(os.path.dirname(__file__), 'transaction.json')
print(file_path)

transaction_dict=json.load(open(file_path))
#print(transaction_dict)

def gettransaction(transaction_dict):
    return  [transaction for transaction in transaction_dict if transaction['status']=='SUCCESS']

def Calculate_total(transaction_dict):
    Total=sum(transaction['amount'] for transaction in successful_transaction)
    print(Total)

def extractcustomerID(transaction_dict):
    customerid=set(transaction['customer_id'] for transaction in transaction_dict)
    print("Unique Customer id",customerid)

successful_transaction=gettransaction(transaction_dict)
Calculate_total(successful_transaction)
extractcustomerID(transaction_dict)
