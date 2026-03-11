# ANIMAL SOUND SYSTEM.

# What to do
# ● Create an abstract class Animal
# ● Create an abstract method sound()
# ● Create a normal method sleep() (common for all animals)
# Then create child classes:
# ● Dog → sound() prints Bark
# ● Cat → sound() prints Meow
# ● Cow → sound() prints Moo
# How it works
# ● Animal class will force all child classes to write their own sound()
# ● But sleep() is common so it can be used directly.
# Main point
# Abstraction means: 
# ✅ forcing child classes to follow rules 
# ✅ hiding implementation details 
# ✅ giving only structure in base class

from abc import ABC, abstractmethod

# Abstract base class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass   # forcing child classes to implement this

    def sleep(self):
        print("Animal is sleeping")


# Child class Dog
class Dog(Animal):
    def sound(self):
        print("Bark")


# Child class Cat
class Cat(Animal):
    def sound(self):
        print("Meow")


# Child class Cow
class Cow(Animal):
    def sound(self):
        print("Moo")


# Main program
dog = Dog()
cat = Cat()
cow = Cow()

dog.sound()
dog.sleep()

cat.sound()
cat.sleep()

cow.sound()
cow.sleep()
