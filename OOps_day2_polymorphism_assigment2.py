class PayPal:

    def process_payment(self, amount):
        return f"Charing {amount} securely via PayPal"

class GPay:

    def process_payment(self, amount):
        return f"Charing {amount} securely via GPay"

class CreditCard:

    def process_payment(self, amount):
        return f"Charing {amount} securely via CreditCard"


payment_registry = {
    "paypal" : PayPal(),
    "gpay" : GPay(),
    "credit_card" : CreditCard()
}

def process_payment(payment_gateway, amount):
    try : 
        return payment_registry.get(payment_gateway).process_payment(amount) 
    except :
        return f"Payment gateway {payment_gateway} is not supported. , -1"

while True:
    p_g = input("Enter the payment gateway : ").strip().lower()
    am = input("Enter the amount : ")
    result = process_payment(p_g, am)
    result_list = result.split(',')
    if result_list[-1].strip() == "-1":
        print(result_list[0])
        break
    print(result_list[0])
    print("==="*10)
    
