'''
Q2. Employee Salary System

Ek Employee class banao.

Requirements:
- Employee name, ID aur basic salary constructor mein lo.
- calculate_salary() method banao.
- HRA = Basic Salary ka 20%.
- DA = Basic Salary ka 10%.
- PF = Basic Salary ka 5%.
- Final salary calculate karke print karo.

'''
class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary
    def calculate_salary(self):
                print('Your Salary:',self.salary)
                hra=self.salary*(20/100)
                print('After HRA Salary: ',hra)
                da=self.salary*(10/100)
                print('After DA Salary: ',da)
                pf=self.salary*(10/100)
                print('After PF Salary: ',pf)
                final_salary=self.salary-(hra+da+pf)
                print('Final salary:',final_salary)
user=Employee(101,'Abhishek',50000)
user.calculate_salary()