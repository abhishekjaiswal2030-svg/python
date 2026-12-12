'''
Q5. Method Overriding Payment System
Ek parent class Payment banao.
Child classes:
- CreditCard
- UPI
- NetBanking
Har child class mein make_payment() method ko override karo aur alag payment message print
'''
class payment:
    def make_payment(self):
        print('payment')
class CreditCard(payment):
    def make_payment(self):
        print("Credit card se payment ho gaya")
class UPI(payment):
    def make_payment(self):
        print("UPI se payment ho gaya")
class NetBanking(payment):
    def make_payment(self):
        print("NetBanking se payment ho gaya")
user=payment()
user_1=CreditCard()
user_2=UPI()
user_3=NetBanking()
user.make_payment()
user_1.make_payment()
user_2.make_payment()
user_3.make_payment()