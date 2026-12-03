'''
11. Coordinate Pairs
Accept a positive integer n. Use nested loops to print every ordered pair (i, j), where both i and j range from
1 to n.
'''
user=int(input("Enter the number: "))
if user>0:
 for i in range(1,user+1):
   for j in range (1,user+1):
     print(i, j)
   
