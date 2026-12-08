'''
Ek BankAccount class banao.
Requirements:
- Constructor mein account holder name, account number aur balance lo.
- deposit() method se money add karo.
- withdraw() method se money withdraw karo.
- Agar balance insufficient hai toh message print karo.
- check_balance() method se current balance show karo
'''
class BankAccount:
    def __init__(self,holder_name,account_number,balance):
                self.holder_name=holder_name
                self.account_number=account_number
                self.balance=balance
    def deposit(self,depo):
            if depo>0:
                    self.balance=self.balance+depo
                    print('Your Balance:',self.balance)
            else:
                    print("Plese enter the Amount:")
    def withdraw(self,withd):
            if withd>0:
                    if self.balance>withd:
                            self.balance=self.balance-withd
                            print('Your Balance:',self.balance)
                    else:
                            print('balance insufficient:',self.balance) 
            else:
                 print("Plese enter the Amount:")   
    def check_balance(self):
        print('Your Balance:',self.balance)
user=BankAccount("abhi",125,4500)
user.check_balance()
user.deposit(500)
user.withdraw(0)