'''
20. Simple Menu-Driven Calculator
Create separate user-defined functions for addition, subtraction, multiplication, and division. Display a
menu and repeatedly ask the user to choose an operation until they select Exit. Handle division by zero.
'''
i=0
while i<0:
 num_1=int(input('Enter the first Number: '))
 ope=str(input('Enter the operator: '))
 num_2=int(input('Enter the second Number: '))

 if ope=="+":
  sum=num_1+num_2
  print(sum)
 elif ope=="-":
  m=num_1-num_2
  print(m)
 elif ope=="*":
  into=num_1*num_2
  print(into)
 elif ope=="/" and (num_1!=0 and num_2!=0):
  d=num_1/num_2
  print(d)
 else:
  print('infinity')  
 break

def add(a,b):
 return a+b

def subtract(a,b):
 return a-b

def multiplie(a,b):
  return a*b

def 

