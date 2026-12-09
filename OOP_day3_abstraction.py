from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class GooglePay(PaymentMethod):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Google Pay")


payment = GooglePay()
payment.pay(500)