class employee:
    def __init__(self,name,designation,salary):
        self.name=name
        self.designation=designation
        self.salary=salary
    def display(self):
        print(f"name: {self.name}|| designation: {self.designation} || salary: {self.salary}")
m=employee("mohan","ceo",2000000)
m1=employee("shreyas","ias",60000)
m.display()
m1.display()