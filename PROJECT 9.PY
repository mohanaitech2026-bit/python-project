def my_decorate(fun):
    def wrapper(name):
        print("before function")
        fun(name)
        print("after function")
    return wrapper

@my_decorate
def welcome(name):
    print("name: ",name)

welcome("MOHAN")