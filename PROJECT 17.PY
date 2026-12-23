class animal:
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        print(f"{self.name} eating")
class dog(animal):
    def __init__(self,name):
        super().__init__(name)
    def make_sound(self):
        print(f"{self.name} eating")
class cat(animal):
    def __init__(self,name,meow):
        super.__init__(name)
        self.meow=meow
    def make_sound(self):
        print(f"{self.name} meows")
m=dog("buddy")
m.make_sound()