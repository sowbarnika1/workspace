import json

customer_data = {
    "customer_id": 101,
    "name": "Arun",
    "balance": 5000
}

load_data=json.dumps(customer_data)
print("Customer data in JSON format: ",load_data)

read_data=json.loads(load_data)
print("Customer ID: ",read_data["customer_id"])