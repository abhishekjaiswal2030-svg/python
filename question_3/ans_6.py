'''
6. Right-Angled Star Pattern
Ask for the number of rows and print a right-angled triangle of stars. For example, for 4 rows: *, **, ***, ****.
'''
user=int(input("Enter the number: "))
for i in range(0,user+1):
 print('*'*i)