class ATM:
    def __init__(self,ac_no,name,ifsc,amount,password):
               self.ac_no=ac_no
               self.name=name
               self.ifsc=ifsc
               self.amount=amount
               self.password=password
    def checkBalance(self):
         print("Balance:",self.amount)
    def deposit(self,user_amount_1):
        if user_amount_1>0:
            self.amount=self.amount+user_amount_1
            print("the amount credit successfull")
            print("Balance:",self.amount)
    def withdraw(self,user_amount):
        if (user_amount<self.amount):
          self.amount=(self.amount-user_amount)
          print("Withdraw Successful")
          print("Balance:",self.amount)
        else:
            print("insuficient balance")
    def check_account(self,a,p):
        if self.password==p and self.ac_no==a:
             return True
        else:
             return False

user_data=[ATM(101,"abhishek","SBI",90000,405),ATM(102,'yash','SBI',5000,405),ATM(103,"div","sbi",50000,405),ATM(104,"himashu","sbi",50000,405),ATM(105,"aarav","sbi",50000,405)]

while True:
    a=int(input('Enter the account no.:'))#102
    p=int(input('Enter the password:'))#405
    f=0
    for i in range(len(user_data)):
        if user_data[i].check_account(a,p):
            f=i
            break
        if f == 0:
            print("---incorrect---")
            continue
        print("----Welcome----")
    while True:    
        print("Press 1 for check the balance:")
        print("Press 2 for deposit:")
        print("Press 3 for withdraw:")
        print("Press 4 for exit")
        u_input = int(input("Enter the Number:"))
        if u_input == 1:
            user_data[f].checkBlance()
        elif u_input == 2:
            user_amount_1=int(input("Enter the ammount:"))
            user_data[f].deposit(user_amount_1)
        elif u_input == 3:
            user_amount=int(input('Withdraw ammount:'))
            user_data[f].withdraw(user_amount)
        elif u_input == 4:
            break
        else:
            print("Plese enter the valid paassword and account number")
