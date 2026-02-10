# Encapsulation
# banking system

class BankAccount:
    account_holder_name="unknown"
    _account_type="savings"

    def __init__(self,pin):
        self.__balance=0
        self.__pin=pin

    def set_account_name(self,name):
        self.acount_holder_name=name

    def get_account_name(self):
        print("The Account name is",self.account_holder_name)

    def set_pin(self,new_pin):
        self.__pin=new_pin
        print("Pin has been set.")

    def get_pin(self):
        return self.__pin

    def verify_pin(self,new_pin):
        return new_pin==self.__pin
    
    def get_balance(self,pin):
        if self.verify_pin(pin):
            return self.__balance
        else:
            return "incorrect pin"
        
    def set_balance(self,pin,amount):
        if self.verify_pin(pin):
            self.__balance+=amount
            print("The updated balance is", self.__balance)
        else:
            print("Enter valid pin")

BA=BankAccount(1234)
print("The old account holder name is",BA.account_holder_name)
BA.account_holder_name="Raj"
print("The updated account holder name is",BA.account_holder_name)
print("The account old pin is",BA.get_pin())
BA.set_pin(9955)
print("The account new pin is",BA.get_pin())
print("The old account balance is",BA.get_balance(9955))
BA.set_balance(9955,100)

    