class student:
  def __init__(self,name,roll_no,marks):
      self.name=name
      self.roll_no=roll_no
      self.marks=marks

  def display(self):
     print("name: ",self.name)
     print("roll_no: ",self.roll_no)
     print("age: ",self.marks)

  def result(self):
     if self.marks>=35:
        print("pass")
     else:
        print("fail") 

d=student("shreyas",101,85)
f=student("mohan",102,30)
d.display()
d.result()
f.display()
f.result()