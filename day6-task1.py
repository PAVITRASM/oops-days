# Polymorphism - payment system -- method overriding
class Payment:
    def pay(self):
        print("Payment done")
class GooglePay(Payment):
    def pay(self):
        print("GooglePay payment done")
class PhonePe(Payment):
    def pay(self):
        print("PhonePe payment done")

obj=Payment()
obj.pay()
obj1=GooglePay()
obj1.pay()
obj2=PhonePe()
obj2.pay()