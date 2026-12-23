def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b==0:
       return "error"
    return a/b

print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")


choice=int(input("enter the choice: "))

a=int(input("enter the first number: "))
b=int(input("enter the second number: "))

if choice==1:
    print("result=",add(a,b))

elif choice==2:
    print("result=",sub(a,b))

elif choice==3:
    print("result=",mul(a,b))

elif choice==4:
    print("result=",div(a,b))
    
else:
    print("invalid choice")                
    