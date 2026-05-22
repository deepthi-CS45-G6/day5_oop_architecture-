class Student:
    def say_hello(self):
        print("Hello Student")
s1=Student()
s1.say_hello()    

class Student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
s1=Student("Deepthi", 20)
print(s1.name)
print(s1.age)
