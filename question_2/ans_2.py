'''
2. Bank Account Using Encapsulation
Create a class named BankAccount with a private attribute __balance.
Requirements:
• Initialize the account holder's name and opening balance through a constructor.
• Create deposit(amount) and withdraw(amount) methods.
• Do not allow zero or negative deposits/withdrawals.
• Do not allow a withdrawal greater than the available balance.
• Create a method get_balance() to return the current balance.
'''
class Bank:
    def __init__(self,ac_no,name,balance):
        self.__ac_no=ac_no
        self.__name=name
        self.__balance=balance
    def deposit(self,depo):
            if depo>0:
                    self.__balance=self.__balance+depo
                    print('Your Balance:',self.__balance)
            else:
                    print("Plese enter the Amount:")
    def withdraw(self,withd):
            if withd>0:
                    if self.__balance>=withd:
                            self.__balance=self.__balance-withd
                            print('Your Balance:',self.__balance)
                    else:
                            print('balance insufficient:',self.__balance) 
            else:
                 print("Plese enter the Amount:")
    def get_balance(self):
            bal=self.__balance
            print('Balance:',bal)       
obj=Bank(101,"Abhi",500000)
obj.get_balance()