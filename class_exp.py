class Customer:
    def __init__(self,id,name,balance):
        self.id=id
        self.name=name
        self.balance=balance

    def display_customer(self):
        print("Customer ID:",self.id)
        print("Customer Name:",self.name)
        print("Customer Balance:",self.balance)


class BankAccount:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance

    def deposite(self,amount):
        self.balance+=amount;
        print("Deposited amount:",self.balance)

class SavingsAccount(BankAccount):
    def calculate_interest(self,rate,amount):
        interest=(self.balance*rate)/100
        print("Interest is: ",interest)

savingaccount=SavingsAccount(12345,10000)
savingaccount.deposite(5000)
savingaccount.calculate_interest(5,10000)


