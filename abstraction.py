#abstraction - completely hiding the data

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod # "@"- decrator is used to hide the class manually
    def sound(self):
        return "some animal sound"

class Dog(Animal):
    def sound(self):
        return "bark"

class Cat(Animal):
    def sound(self):
        return "meow"

def make_sound(a):
    print(a.sound())

cat = Cat()
dog = Dog()
#animal = Animal()

make_sound(cat)
make_sound(dog)
#make_sound(animal)