'''
9. Repeated-Number Triangle
For n rows, print: 1 / 2 2 / 3 3 3 / 4 4 4 4. The value in each row should equal the row number.
'''
user=int(input("Enter the number: "))
for row in range(1, user + 1):
  for num in range(1, row + 1):
    print(num, end=" ")
 print(row)