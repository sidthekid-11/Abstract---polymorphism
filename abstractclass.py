from abc import ABC, abstractmethod

class absclass(ABC):
    def print(self,x):
        print("The value of x has been passed:",x)
    
    @abstractmethod
    def task(self):
        print("I am inside absclass.")

class test_class(absclass):
    def task(self):
        print("This message is inside the task class.")
    
obj = test_class()
obj.task()
obj.print(46)