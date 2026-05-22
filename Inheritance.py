#Hierarchical Inheritance
class Animal:
    def sound(self):
        print("Animal Sound")
class Dog(Animal):
    def bark(self):
        print("Dog Barking")
class Cat(Animal):
    def meow(self):
        print("Cat meowing")
dog=Dog()
cat=Cat()
dog.sound()
dog.bark()
cat.sound()
cat.meow()

#Multiple Inheriitance
class Father:
    def money(self):
        print("Money")
class Mother:
    def care(self):
        print("Care")
class Child(Father, Mother):
    pass
c1=Child()
c1.money()
c1.care()

#Multilevel Inheritance
class Grandparent:
    def house(self):
        print("House")
class Parent(Grandparent):
    def car(self):
        print("Car")
class child(Parent):
    def Bike(self):
        print("Bike")
c1=child()
c1.house()
c1.car()
c1.Bike()