class bankaccount:
    def __init__(self,account_number,balance):
        self.__account_number=account_number
        self.__balance=balance

    def check_balance(self):
        print(f"balance is : {self.__balance}")

    def deposite(self,amount):
        self.__balance += amount
        print(f"deposite successful - balance is : {self.__balance}")

    def withdraw(self,amount):
        if self.__balance < amount:
            print("insufficient balance")
        else:
            self.__balance -= amount
            print(f"withdraw successful - balance: {self.__balance}")
m=bankaccount(123,100)
m.check_balance()
m.deposite(100)
m.withdraw(10)
m.withdraw(200)