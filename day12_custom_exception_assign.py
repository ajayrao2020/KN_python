'''
A custom exception is an error type you create to describe 
a specific problem in your program. 
For example, 
a bank account program can raise InsufficientBalanceError
 when someone tries to withdraw more money than they have.
'''
class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(
            f"You tried to withdraw ₹{amount}, but your balance is ₹{balance}."
        )

    return balance - amount


try:
    remaining_balance = withdraw(500, 1200) # balance is 500 and withdraw amount is 1200
    
    print(f"Remaining balance: ₹{remaining_balance}")
except InsufficientBalanceError as e:
    print(f"Withdrawal failed. {e}")