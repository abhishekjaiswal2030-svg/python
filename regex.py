import re
# s='Abhishek jaiswal abhishekjaiswal2030@gmail.com 8542990187  abhi_2030'
# # t=re.findall('[a-zA-Z0-9]+',s)
# # l=re.split(' ',s)
# # print(t)
# # print(l)
# h=re.findall('\\W+',s)
# s='Ajeet@mishra.com'
# t=re.findall('m[a-z.]+',s)
# print(t)
# g='abhishek 2605460'
# print(re.findall('[^0-9][a-z]+',g))
# p=(re.search('abhishek',g))
# print(re.search('abhishek',g))
# print(p.group())
# print(p.start(),'to',p.end())
mail='abhishekjaiswal2030@gmail.com'
d=re.findall('[a-z0-9@a-z.com]+',mail)
print(d)
d='str'
print(lis)

# while True:
#     s=input('::::::::::::::')
#     if s==re.findall('[\\d\\D\\w\\W]+',s):
#         print('Right password :::',s)
#         break
#     else :
#         print('wrong password')


# s='abhsek'
# f=re.findall('[\\d\\D\\w\\W]',s)
# print(f)

