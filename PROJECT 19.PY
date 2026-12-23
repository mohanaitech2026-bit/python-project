class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_info(self):
        print(f"name: {self.name} marks: {self.marks}")
m=student("mohan",100)
s=student("shreyas",200)
m.display_info()
s.display_info()