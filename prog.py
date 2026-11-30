
class Animal:
    def sound(self):
        print("Animal make a sound")
class Dog(Animal):
    def sound(self):
        print("dog makes bow")
class Cat(Animal):
    def sound(self):
        print("cat makes sound as meow")
class Cow(Animal):
    def sound(self):
        print("cow makes a sound as amba")
a=Dog()
b=Cat()
c=Cow()
a.sound()
b.sound()
c.sound()