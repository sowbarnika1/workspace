system_a = [
    {"id": 101, "amount": 5000},
    {"id": 102, "amount": 3000},
    {"id": 103, "amount": 7000}
]
system_b = [
    {"id": 102, "amount": 3000},
    {"id": 103, "amount": 7500},
    {"id": 104, "amount": 2000}
]

ids_in_a = set([transaction["id"] for transaction in system_a])
ids_in_b = set([transaction["id"] for transaction in system_b])

union_ids = ids_in_a.union(ids_in_b)
print("Union of IDs from both systems: ", union_ids)

intersection_ids = ids_in_a.intersection(ids_in_b)
print("Intersection of IDs from both systems: ", intersection_ids)

Transactions_in_a_not_in_b = ids_in_a.difference(ids_in_b)
print("Transactions in system A but not in system B: ", Transactions_in_a_not_in_b)

transactions_in_b_not_in_a = ids_in_b.difference(ids_in_a)
print("Transactions in system B but not in system A: ", transactions_in_b_not_in_a)

customers = [
    {"id": 101, "name": "Arun"},
    {"id": 102, "name": "Priya"},
    {"id": 103, "name": "Kumar"}
]

customer_dict = {customer["id"]: customer["name"] for customer in customers}
print("Customer dictionary: ", customer_dict)