# file=open(,'r')
# # file.write('Abhishek')
# c = 0
# for line in file:
#     c = c + 1
# print(c)
# count=0
# for line in file:
#     words = line.split()
#     count = count + len(words)
# print("Number of words:", count)
# file=open('i_file(1).py','r')
# d=input('name:')
# c = 0
# for line in file:
#     c = c + 1
# file.close()
file=open('i_file(1).py','a')
# file.write(f'input={d}\n')
# file.write(f'total_line={c}\n')

for j in range(1,11):
    for i in range(1,11):
        file.write(f'{j}*{i}={j*i}\n')

file.close()


# f=open('i_file(1).py','w')
# a=int(input(':::::'))
# b=int(input(':::::'))
# # f.write("abhisherk")
# # f.write('a=',a)
# f.write(f'\na={a}\n')
# f.write(f'b={b}\n')
# c=a+b
# print(':::::',c)
# f.write(f'c=a+b\n=={c}\n')
# for i in range(1,11):
#     print(f'2 * {i} = {i*2}')
#     f.write(f'2 * {i} = {i*2}\n')

