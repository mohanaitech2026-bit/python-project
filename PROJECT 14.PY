from functools import reduce  
students=["mohan","shreyas","arun"]
marks=[85,32,90]
result={students[1]:marks[1] for i in range(len(students))}
print(result)
passes=list(filter(lambda x: x>35,marks))
print(passes)
add=list(map(lambda x: x+5,marks))
print(add)
sub=reduce(lambda a,b:a+b,marks)
print(sub)
average=sub/len(marks)
print(average)