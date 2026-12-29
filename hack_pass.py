user_password='0123456789'
pass_key=open('pass_key.py','r')
line=(pass_key.readlines())
found=False
for i in line:
    i=i.strip()
    if i==user_password:
        print(f'User password:{i}')
        found=True
        break
if not found:
    print('User password not found')
pass_key.close()

