class Bank_Account:
    def __init__(self,balance):
        self.balance=balance
    def show_balanace(self):
        print(f"The balance in your account is {self.balance} rupees.")
class Savings_Account(Bank_Account):
    def add_interest(self):
        interest=self.balance*0.05
        self.balance+=interest
        print("Interest is added")
s1=Savings_Account(5000)
s1.show_balanace()
s1.add_interest()
s1.show_balanace()
s1.add_interest()
s1.show_balanace()
    