'''
Polymorphism means you can use the same method call 
on different objects, and each object can respond in its own way.
Think of a dog and a cat. Both can speak().
 The dog barks, and the cat meows.
'''
class Dog:
    def speak(self):
        print("Woof!")


class Cat:
    def speak(self):
        print("Meow!")


animals = [Dog(), Cat()]

for animal in animals:
    animal.speak()