class Bank:
    def __init__(self,ac_no,name,ifsc,age,amount,password):
               self.__ac_no=ac_no
               self.__name=name
               self.__ifsc=ifsc
               self.__age=age
               self.__amount=amount
               self.__password=password
              
    def checkBlance(self):
              #self.p=int(input("Password: "))
              #if self.__password==self.p:
                print(self.__amount)
              #else:
               #      print("---incorrect---")
    def debit(self,user_amount):
              #self.p=int(input("Password: "))
              #if self.__password==self.p:
                if(user_amount<self.__amount):
                  self.__amount=self.__amount-user_amount
                  print("the amount Debit successfull")
                else:
                  print("insuficient balance")
              #else:
               #   print("---incorrect---")
           
    def credit(self,usm):
                  #self.p=int(input("Password: "))
                  #if self.__password==self.p:
                    usm=input()
                    self.__amount=self.__amount+usm
                    print("the amount credit successfull")
                    return self.__amount
                  #else:
                   #  print("---incorrect---")
    def change_name(self,name):
            self.p=int(input("Password: "))
            if self.__password==self.p:
               self.__name=name
            else:
              print("---incorrect---") 
    def checkaccount(self,a,p):
              if self.__password==p and self.__ac_no==a:
                return True
              else:
                return False     

user_data=[Bank(101,"abhishek","SBI",24,4000,405),Bank(102,'jais','SBI',26,5000,405),Bank(103,"div","sbi",23,50000,405)]
# a = int(input("Account id: "))
# p = int(input("Password: "))
# found = -1
# for i in range(len(user_data)):
#     if user_data[i].checkaccount(a,p):
#         found = i
#         break
# if found == -1:
#     print("---incorrect---")
# else:
#     print("----Welcome----")
#     print("Position:", found)



while True:
    a = int(input("Account id: "))
    p = int(input("Password: "))
    f = -1
    for i in range(len(user_data)):
        if user_data[i].checkaccount(a, p):
            f = i
            break
    if f == -1:
        print("---incorrect---")
        continue
    print("----Welcome----")

    print("Press 1 for check the balance:")
    print("Press 2 for debit:")
    print("Press 3 for credit:")
    print("Press 4 for exit")
    u_input = int(input("Enter the Number"))
    if u_input == 1:
        user_data[f].checkBlance()
    elif u_input == 2:
        amt = int(input("Enter amount: "))
        user_data[f].debit(amt)
    elif u_input == 3:
        amt = int(input("Enter amount: "))
        user_data[f].credit(amt)
    elif u_input == 4:
        break
    else:
        print("Plese enter the valid input")