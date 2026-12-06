class Bank:
    ac_no="None"
    def __init__(self,ac_no,name,ifsc,age,amount):
               self.ac_no=ac_no
               self.name=name
               self.ifsc=ifsc
               self.age=age
               self.amount=amount
              
    def checkBlance(self):
          print(self.amount)
    def debit(self,user_amount):
           if(user_amount<self.amount):
                  self.amount=self.amount-user_amount
                  print("the amount Debit successfull")
           else:
                  print("insuficient balance")
    def credit(self,user_amount):
                  self.amount=self.amount+user_amount
                  print("the amount credit successfull")
                  return self.amount
    def change_name(self,name):
            self.name=name

user_1=Bank(101,"abhishek","SBI",24,4000)
user_1.debit(50000)
user_1.checkBlance()
user_2=Bank(102,'jais','SBI',26,5000)
print(user_2.amount)
user_2.credit(5000)
user_2.checkBlance()
user_3=Bank(103,"div","sbi",23,50000)
user_3.credit(5000)
user_3.checkBlance()
user_3.change_name("ajeet")
print(user_3.name)