from collections import Counter
documents = [
    "loan_policy",
    "account_policy",
    "loan_policy",
    "fraud_policy",
    "account_policy"
]

set_doc=set(documents)
print(set_doc)

dict=dict(Counter(documents))
print(dict)

