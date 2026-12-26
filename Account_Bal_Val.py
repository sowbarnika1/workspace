def Validate_account_balance(Amount,Balance):
    try:
        if Amount <=0:
            raise ValueError("Invalid withdrawal amount")
    except ValueError as e:
        print("Error:", e)
        if Balance >= Amount:
            print("Account has sufficient balance")
            Balance -= Amount
            return Balance
        else:
            print("Account has insufficient balance")
            return Balance
    
def Calculate_simple_interest(principal_amount, rate_of_interest, time_period):
    simple_interest=(principal_amount*rate_of_interest*time_period)/100
    print("Simple Interest is: ",simple_interest)

Customer_name="Sowmiya"
balance_amount=10000
Withdrawal_amount=-5000
Calculate_simple_interest(10000, 5, 2)

balance_amount=Validate_account_balance(Withdrawal_amount, balance_amount)
print("Remaining balance: ",balance_amount)