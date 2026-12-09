#Example: A bank account
'''
Step by step
1. BankAccount("Ajay") runs __init__(). 
The account starts with a public owner and a balance of 0.
2. account.deposit(1000) 
checks that 1000 is positive, then adds it to the balance.
3. account.withdraw(300) 
checks that 300 is positive and the account has enough funds. The balance becomes 700.
4. account.withdraw(800) 
raises a ValueError before the subtraction. The balance stays at 700.
5. account.get_balance() 
lets the caller read the balance through a public method.
'''
class BankAccount:
    def __init__(self, owner):
        self.owner = owner       # Public attribute
        self.__balance = 0       # Name-mangled attribute

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Ajay")

print(account.owner)          # Ajay

account.deposit(1000)
account.withdraw(300)
print(account.get_balance())  # 700

try:
    account.withdraw(800)
except ValueError as error:
    print(error)              # Insufficient balance.

print(account.get_balance())  # 700

# name mangling works
'''
When Python sees self.__balance written inside BankAccount,
 it rewrites that attribute name to _BankAccount__balance.
'''
print(account.__balance)              # Raises AttributeError
print(account._BankAccount__balance)  # Would print 700 if run separately
# Raises AttributeError it will give  print(account.__balance)

