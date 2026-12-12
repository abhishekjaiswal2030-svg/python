'''
Q6. Encapsulation – ATM Machine
Ek ATM class banao.
Requirements:
- Balance ko private variable banao.
- __balance ka use karo.
- deposit() method se amount add karo.
- withdraw() method se amount deduct karo.
- Direct balance access nahi hona chahiye.
- Balance check karne ke liye getter method banao.
'''
class ATM:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Please enter a positive amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Please enter a positive amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


user = ATM(50000)
user.deposit(10000)
user.withdraw(40000)
print("Balance:", user.get_balance())   # Balance: 20000