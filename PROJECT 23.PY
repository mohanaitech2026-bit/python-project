class shape:
    def calculate_area(self):
        print("area calculation")

class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def calculate_area(self):
        print(f"area is : {3.14*self.radius * self.radius}")

class rectangle(shape):
    def __init__(self,length,breath):
        self.length=length
        self.breath=breath
    def calculate_rectangle(self):
        print(f"rectangle is: {2*self.length + self.breath}")
c=circle(5)
d=rectangle(3,2)
c.calculate_area()
d.calculate_rectangle()