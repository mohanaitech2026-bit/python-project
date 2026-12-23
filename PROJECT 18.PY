class mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print(f"mobile:  {self.brand} cost {self.price}")
m1=mobile("nokia",10000)
m2=mobile("iphone",120000)
m1.display()
m2.display()
