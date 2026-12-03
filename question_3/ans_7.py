'''
7. Inverted Star Pattern
Ask for the number of rows and print an inverted right-angled triangle of stars.
'''
user=int(input("Enter the number: "))
for i in range(0,user+1):
 print('*'*(user-i))