def my_decorate(fun):
    def wrapper():
        print("before function")
        fun()
        print("after function")
    return wrapper

@my_decorate
def welcome():
    print("welcome to python")
welcome()