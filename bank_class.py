class Bank:
    def __init__(self,ac_no,name,ifsc,age,amount,password):
               self.__ac_no=ac_no
               self.__name=name
               self.__ifsc=ifsc
               self.__age=age
               self.__amount=amount
               self.__password=password
              
    def checkBlance(self):
              self.p=int(input("Password: "))
              if self.__password==self.p:
                print(self.__amount)
              else:
                print("---incorrect---")
    def debit(self,user_amount):
              self.p=int(input("Password: "))
              if self.__password==self.p:
                if(user_amount<self.__amount):
                  self.__amount=self.__amount-user_amount
                  print("the amount Debit successfull")
                else:
                  print("insuficient balance")
              else:
                  print("---incorrect---")     
    def credit(self,usm):
                  self.p=int(input("Password: "))
                  if self.__password==self.p:
                    usm=input()
                    self.__amount=self.__amount+usm
                    print("the amount credit successfull")
                    return self.__amount
                  else:
                     print("---incorrect---")
    def change_name(self,N):
            self.p=int(input("Password: "))
            if self.__password==self.p:
               self.__name=N
            else:
              print("---incorrect---") 
    def checkaccount(self,a,p):
              if self.__password==p and self.__ac_no==a:
                return True
              else:
                return False     

user_data=[Bank(101,"abhishek","SBI",24,4000,405),Bank(102,'jais','SBI',26,5000,405),Bank(103,"div","sbi",23,50000,405)]
