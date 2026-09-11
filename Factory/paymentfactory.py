class PaymentFactory:
    def create_payment(self, payment_type):
        if payment_type == "credit_card":
            return CreditCardPayment()
        elif payment_type == "paypal":
            return PaypalPayment()
        else:
            raise ValueError("Invalid payment type")

class CreditCardPayment:
    def pay(self, amount):
        print(f"Credit Card Payment of ${amount}")

class PaypalPayment:
    def pay(self, amount):
        print(f"Paypal Payment of ${amount}")