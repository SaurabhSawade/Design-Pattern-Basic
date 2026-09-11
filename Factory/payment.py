from paymentfactory import PaymentFactory

factory = PaymentFactory()
payment = factory.create_payment("paypal")
payment.pay(100)

payment2 = factory.create_payment("credit_card")
payment2.pay(250)