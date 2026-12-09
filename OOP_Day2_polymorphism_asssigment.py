class GooglePay:
    def pay(self, amount):
        print(f"Simulated Google Pay payment of ₹{amount}")


class PayPal:
    def pay(self, amount):
        print(f"Simulated PayPal payment of ₹{amount}")


class CreditCard:
    def pay(self, amount):
        print(f"Simulated credit card payment of ₹{amount}")


def process_payment(payment_method, amount):
    if amount <= 0:
        print("Payment amount must be greater than zero.")
        return

    payment_method.pay(amount)


print("1. Google Pay")
print("2. PayPal")
print("3. Credit card")

payment_methods = {
    "1": GooglePay(),
    "2": PayPal(),
    "3": CreditCard(),
}

choice = input("Choose a payment method (1, 2, or 3): ").strip()
payment_method = payment_methods.get(choice)

if payment_method is None:
    print("Invalid payment method.")
else:
    try:
        amount = int(input("Enter the amount in whole rupees: "))
        process_payment(payment_method, amount)
    except ValueError:
        print("Please enter a whole number.")

'''
Where does polymorphism happen?
1. You choose 2, so the dictionary gives you a PayPal object.
2. process_payment(payment_method, 500) checks that the amount is positive.
3. The line payment_method.pay(amount) runs PayPal’s pay() method. 
If you choose 1, that same line runs GooglePay’s method. 
If you choose 3, it runs CreditCard’s metho
'''