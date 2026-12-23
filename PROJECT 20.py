class movie:
    def __init__(self,title,rate):
        self.title=title
        self.rate=rate
    def display(self):
        print(f"title {self.title} rating {self.rate}")
m=movie("kantara",10000000)
m.display()