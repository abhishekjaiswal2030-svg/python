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
for i in range(1,11):
    file.write(f'2*{i}={2*i}\n')
