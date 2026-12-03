'''
12. Multiplication Grid
Accept a positive integer n and print an n × n multiplication grid. Each cell should contain the product of its row and column numbers.
'''
user=int(input("Enter the number: "))
if user>0:
 for i in range(1,user+1):
  for j in range(1,user+1):
   print(i*j, end="\t")
  print()
else:
 print("Please enter a positive integer.")