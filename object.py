class Car:
    def __init__(self, name, color):
        self.name=name
        self.color=color
    def details(self):
        print(f"Car Name: {self.name}, color: {self.color}")
c1=Car("BMW", "Black")
c2=Car("Audi", "White")
c1.details()
c2.details()

class Mobile:
    def __init__(self, company, price):
        self.company=company
        self.price=price
    def details(self):
        print(f"Mobile Company: {self.company}, Price: {self.price}")
m1=Mobile("Apple", 70000)
m2=Mobile("iPhone", 80000)
m1.details()
m2.details()
    


