#Q1. Create a Class
# class Student:
#     name= "suruchi"
#     age=22

# s1=Student()
# print(s1.name,s1.age)

# Q2. Create an Object Car naam ki class banaiye.
# class Car:
#     brand="Toyoto"
#     color="Black"

# s1= Car()
# print(s1.brand,s1.color)

# Q3. Multiple Objects
# Employee naam ki class banaiye.

# class Employee:
#     id=101
#     name="Riya"
#     salary=40000
#     age=24

# s1=Employee()
# print(s1.id,s1.name,s1.salary,s1.age)

# s2=Employee()
# print(s2.id,s2.name,s2.salary,s2.age)

# Q4. Constructor (__init__)
# Student class banaiye.

# class Student:
#     def __init__(self,name,age,roll_no,):
#         self.name=name
#         self.age=age
#         self.roll_no=roll_no

# s1=Student("suruchi",22,101)
# s2=Student("riya",23,102)

# print(s1.name,s1.age,s1.roll_no)
# print(s2.name,s2.age,s2.roll_no)

# Q5. Self Keyword – Mobile Class
# Mobile naam ki class banaiye.

# class mobile:
#     def __init__(self,brand,price):
#         self.brand=brand
#         self.price=price

# s1=mobile("sumsung",25000)
# s2=mobile("apple",70000)

# print(s1.brand,s1.price)
# print(s2.brand,s2.price)

# Q6. Create a Method
# Calculator naam ki class banaiye.

# class calculator:
#     def add(self,a,b,c):
#         print(a+b+c)

# c1=calculator()
# c1.add(30,12,20)

# class calculate:
#     def multi(self,a,b):
#         print(a*b)
# m1=calculate()
# m1.multi(20,2)

# Q7. Multiple Methods – BankAccount

# class BankAccount:
#     def  __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def deposit(self,amount ):
#         self.balance=self.balance+amount
#         print(self.balance)
#     def withdraw(self,amount):
#         self.balance=self.balance-amount
#         print(self.balance)
        
# s1=BankAccount("ruchi",5000)
# s1.deposit(2000)
# s1.withdraw(4000)

#Q8. Instance Variables

# class Laptop:
#     def __init__(self,brand,ram,price):
#         self.brand=brand
#         self.ram=ram
#         self.price=price

# s1=Laptop("Dell","8 GB",60000)
# s2=Laptop("hp","16 GB",80000)

# print(s1.brand,s1.ram,s1.price)
# print(s2.brand,s2.ram,s2.price)

# Q9. Class Variable vs Instance Variable

# class Employee:
#     company = "TCS"
#     def __init__(self,name, salary):
#         self.name=name
#         self.salary=salary

# obj1=Employee("Rahul",25000)
# obj2=Employee("Priya",30000)

# print(obj1.name,obj1.salary,obj1.company)
# print(obj2.name,obj2.salary,obj2.company)

# Q10. Final Challenge – Bank Class

# class Bank:
#     def __init__(self,account_holder,account_no,balance):
#         self.account_holder=account_holder
#         self.account_no=account_no
#         self.balance=balance

#     def check_balance(self):#account detail chek krni hai 
#         print(self.account_holder)
#         print(self.account_no)
#         print(self.balance)


#     def deposit(self,amount): #paisa deposit krna 
#         self.balance=self.balance+amount
#         print("after deposit",self.balance)


#     def withdraw(self,amount): #paisa withdraw krna 
#         if amount <= self.balance:
#             self.balance = self.balance-amount
#             print("After Withdraw:",self.balance)
#         else:
#             print("Insufficient Balance")
        
#     #object create krna 
# s1=Bank("Ruchi",101,5000)

# #method call krna
# s1.check_balance
# s1.deposit(2000)
# s1.withdraw(3000)



# class Dmart:
#     def __init__(self, customer_id, customer_name, total_purchase):
#         self.customer_id = customer_id
#         self.customer_name = customer_name
#         self.total_purchase = total_purchase

#     def discount(self):
#         if self.total_purchase >= 5000:
#             discount = self.total_purchase * 10 / 100
#             final_amount = self.total_purchase - discount

#             print("Discount:", discount)
#             print("Final Amount:", final_amount)

#         else:
#             print("No Discount")
#             print("Final Amount:", self.total_purchase)


# customer1 = Dmart(101, "Abhi", 6000)
# customer1.discount()



        