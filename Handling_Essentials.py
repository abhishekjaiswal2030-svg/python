print('================================')
file=open('import_H_E.py','r')
# f=(file.readline(),file.readline()) #read one by one line if you write multiple time type and str
f=(file.readlines())
print(type(f[1]))
# f_1=(file.readlines())#read all line in once and list
# print((f))
# print(f_1)
# print(type(f))
# print(type(f_1))
# file=open('import_H_E.py','w') 
# file.writelines('I am best now I am god of war.')#overwrite all writen in py file by this line 
# file=open('import_H_E.py','a')
# file.writelines('\nGTA-6') # write a line after py file 
# file.close()
