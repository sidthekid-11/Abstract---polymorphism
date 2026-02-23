from abc import ABC, abstractmethod

class Animal(ABC):
    def sound(self):
        pass

class Human(Animal):
    def sound(self):
        print("I can Talk")

class Dog(Animal):
    def sound(self):
        print("I can Bark")

class Lion(Animal):
    def sound(self):
        print("I can Roar")

class Snake(Animal):
    def sound(self):
        print("I can Hiss")

A=Human()
A.sound()

B=Dog()
B.sound()

C=Lion()
C.sound()

D=Snake()
D.sound()
