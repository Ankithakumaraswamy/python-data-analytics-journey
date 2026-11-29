class Animal(): #parent class #hirarchial inheritance
    def sound(self):
        return "some animal sound"

class Dog(Animal): #child class
    def sound(self):
        return "bark"

class Cat(Animal): #child class
    def sound(self):
        return "meow"

def make_sound(a):
    print(a.sound())

cat = Cat()
dog = Dog()
animal = Animal()

make_sound(cat)
make_sound(dog)
make_sound(animal)