from abc import ABC, abstractmethod

class A(ABC):

  def __init__(self, name):
    self.name = name

  @abstractmethod
  def show(self):
    print(f'Name:{self.name}')

class B(A):

  def __init__(self, name, semester):
    super().__init__(name)
    self.semester = int(semester)

  def show(self):
    super().show()
    print(f'Semester:{self.semester}')

b = B('Riya', '3')
b.show()
# obj=A('jaiswal')
obj_1=B('Abhishek',6)
obj_1.show()