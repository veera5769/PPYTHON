# c=int(input("enter anumber"))
# a=int(input("enter a deposit amount"))
# b=int(input("enter a withdraw amount"))
class Account:
    def __init__ (self, account_number, balance=0):
        self.account_number =account_number
        self.balance = balance

    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"your deposit balance {amount}",f"new balance {self.balance}")
    def withdraw (self,amount):
        if(amount>self.balance):
            print("insufficient balance")
        else:
            self.balance=self.balance-amount
            print(f"your withdraw balance {amount}",f"new balance {self.balance}")
acc1=Account(1001,2000)
print(acc1.account_number)
print(acc1.deposit(5000))
print(acc1.withdraw(783))

