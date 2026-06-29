class Student:
    # data
    name="ABEL"
    age=22
    # methods
    def add(self,a,b):
        return a+b
    
# main
s1=Student()
print(s1.name)
print(s1.age)
print(s1.add(10,10))
