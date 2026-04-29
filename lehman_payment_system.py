class Payable:
    def __init__(self):
        pass

    def processPayment(self):
        pass

    def getPaymentStatus(self):
        pass

class PaymentMethod(Payable):
    totalTransactions = 0
    def __init__(self, accountHolder, balance):
        super().__init__()
        self._accountHolder = accountHolder
        self._balance = balance
    
    def validateAccount(self):
        pass

class CreditCard(PaymentMethod):
    def __init__(self, accountHolder, balance, creditLimit):
        super().__init__(accountHolder, balance)
        self.__creditLimit = creditLimit
    
    def processPayment(self, amount):
        if amount > self._balance + self.__creditLimit:
            print("Transaction Declined.")
        else:
            self._balance -= amount
            PaymentMethod.totalTransactions += 1
            print("Transaction Approved.")
    
    def validateAccount(self):
        print(f"Validating account for {self._accountHolder}")

class MealPlan(PaymentMethod):
    def __init__(self, accountHolder, balance):
        super().__init__(accountHolder, balance)

    def validateAccount(self):
        if self._balance < 0:
            print("Invalid Account")
        else:
            print("Valid Account")

    def processPayment(self, amount):
        if amount > self._balance:
            print("Transaction Declined")
        else:
            self._balance -= amount
            PaymentMethod.totalTransactions += 1
            print("Transaction Approved. ")

if __name__ == "__main__":
    
    lunch = MealPlan("Batman", 110)
    visa = CreditCard("Superman", 1000, 5000)

    paymentQueue = [lunch, visa]

    for i in paymentQueue:
        i.processPayment(50.0)
        i.validateAccount()

    print(PaymentMethod.totalTransactions)

