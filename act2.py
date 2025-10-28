from abc import ABC, abstractmethod
class Animal(ABC):
    def smth(self):
        pass
class Human(Animal):
    def smth(self):
        print("I can walk and run.")
class Snake(Animal):
    def smth(self):
        print("I can crawl.")
class Dog(Animal):
    def smth(self):
        print("I can walk.")
class Lion(Animal):
    def smth(self):
        print("I can roar.")
h = Human()
s = Snake()
d = Dog()
l = Lion()
h.smth()
s.smth()
d.smth()
l.smth()