class calculator:
    def add(self,*args):
        total=0
        for i in args:
            total+=i
        print(total)
m=calculator()
m.add(20,30)
m.add(10,20,30,40)


class student:
    def details(self,**kwargs):
        for key,value in kwargs.items():
            print(key,":",value)
m=student()
m.details(name="mohan",age=18)
