class student:
    def __init__(self,name):
        self.name=name
class studentdatabase(student):
    def save(self):
        print(f"name saved {self.name}")
class reportcard(student):
    def generate(self):
        print(f"{self.name}")
m=studentdatabase("mohan")
m.save()
d=reportcard("mohan")
d.generate()
