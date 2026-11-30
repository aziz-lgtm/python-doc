# What Is Abstraction?
# Abstraction is the process of hiding complex implementation details and showing only the essential features of an object or system. Think of it as focusing on what something does rather than how it does it.

# A Real-World Example of Abstraction
# To illustrate abstraction, imagine you're driving a car. When you're in the driver's seat, you interact with essential parts like the steering wheel, shifter, and the accelerator and brake pedals. You don't need to know the intricate details of how the engine works, how the transmission shifts gears, or the physics behind the braking system, as all of those are the complex implementation details.

# Abstraction in Python with the abc Module
# Abstraction in Python with the abc Module

# Abstraction in Python with the abc Module
from abc import ABC, abstractmethod

# Define an abstract base class
class AbstractClass(ABC):
    @abstractmethod
    def abstract_method(self):
        pass

# Concrete subclass that implements the abstract method
class ConcreteClassOne(AbstractClass):
    def abstract_method(self):
        print('Implementation in ConcreteClassOne')

# Another concrete subclass
# class ConcreteClassTwo(AbstractClass):
#     def abstract_method(self):
#         print('Implementation in ConcreteClassTwo')

# Using an Abstract Base Class

from abc import ABC, abstractmethod

class Animal(ABC): # Inherits from abstract base class
   @abstractmethod # Abstract method decorator
   def make_sound(self):  # The method subclasses must override
       pass

# Concrete class that will override the abstract method
class Dog(Animal):
   def make_sound(self):
       print('Woof!')

# Another concrete class that will override the abstract method
class Cat(Animal):
   def make_sound(self):
       print('Meow!')

# Another concrete class that will override the abstract method
class Monkey(Animal):
   def make_sound(self):
       print('Ooh ooh aah aah!')

# Create instances of each concrete class
animals = [Dog(), Cat(), Monkey()]

# Loop through the instances to call the make_sound method
for animal in animals:
   animal.make_sound()

# Output:
# Woof!
# Meow!
# Ooh ooh aah aah!

# In this example:

# We are importing the ABC class and abstractmethod from the abc module.
# We then create an Animal class that inherits from ABC, and create an abstract method make_sound in it that subclasses must implement to be instantiated.
# We create the concrete classes Dog, Cat, and Monkey, which must override the make_sound abstract method.
# We instantiate the concrete classes and call their make_sound method to show how each of them implements the make_sound abstract method in its own way.

# Abstract Classes Cannot Be Instantiated
# dog = Animal() 
# TypeError: Can't instantiate abstract class Animal 
# without an implementation for abstract method 'make_sound'

# The same rule applies to subclasses that don't provide an implementation for the abstract method. Even if you define a subclass of Animal, you can't instantiate it until it provides or inherits a concrete implementation of make_sound. Here's an example showing that:
# class Bird(Animal):
#     pass

# bird = Bird()
# TypeError: Can't instantiate abstract class Bird 
# without an implementation for abstract method 'make_sound'

# Abstract Classes with Instance Attributes

from abc import ABC, abstractmethod

# The blueprint for any toy that can speak
class TalkingToy(ABC):
   def __init__(self, name):
       self.name = name
   @abstractmethod
   def speak(self):
       pass

class RobotToy(TalkingToy):
   def speak(self):
       print(f'{self.name} says beep boop! I am a robot!')

class TeddyBearToy(TalkingToy):
   def speak(self):
       print(f"{self.name} says hug me! I'm cuddly!")

class DinosaurToy(TalkingToy):
   def speak(self):
       print(f'{self.name} says ROOOOAR!')

# Create toys
rusty = RobotToy('Rusty')
fluffy = TeddyBearToy('Fluffy')
rex = DinosaurToy('Rex')

toys = [rusty, fluffy, rex]
for toy in toys:
   toy.speak()

# Output:
# Rusty says beep boop! I am a robot!
# Fluffy says hug me! I'm cuddly!
# Rex says ROOOOAR!

# We have an abstract base class TalkingToy that defines a blueprint for any toy that can speak.
# The subclasses RobotToy, TeddyBearToy, and DinosaurToy implement the speak method in their own way.
# When we create instances of these subclasses and call the speak method, each toy speaks in its own unique way.

# How Abstraction Keeps Complex Systems Organized
# In conclusion, abstraction in Python simplifies complex systems by increasing reusability.

# You've seen how you can reuse a single method from an abstract class across multiple subclasses while forcing each subclass to provide its specific behavior.

# This approach keeps your code organized, flexible, and easier to maintain, especially as your application grows.