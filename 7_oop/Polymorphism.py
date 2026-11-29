# What Is Polymorphism and How Does It Promote Code Reuse?

# Polymorphism allows methods in different classes to share the same name but perform different tasks. You call the same method name on different objects, and each responds in its own way.

# class A:
#    def action(self): ...

# class B:
#    def action(self): ...

# class C:
#    def action(self): ...

# A().action()
# B().action()
# C().action()

class Cat:
   def speak(self):
       return "A cat meows"

class Bird:
   def speak(self):
       return "A bird tweets"
  
class Monkey:
   def speak(self):
       return "A monkey ooh ooh aah aah ooh ooh aah aah"

def animal_sound(animal):
   print(animal.speak())

animal_sound(Cat())
animal_sound(Bird())
animal_sound(Monkey())

# In this example, animal_sound() is a function that takes any object with a speak() method.


# Here's another example, this time with instances and an attribute:

class Twitter:
   def __init__(self, content):
       self.content = content

   def post(self):
       return f" Tweet: '{self.content}' (280 chars max)"

class Instagram:
   def __init__(self, content):
       self.content = content

   def post(self):
       return f" Instagram Post: '{self.content}' +  filters"

class LinkedIn:
   def __init__(self, content):
       self.content = content

   def post(self):
       return f" LinkedIn Article: '{self.content}' (Professional Mode)"

def start(social_media):
   print(social_media.post())  # Calls .post() on any object

# Instances
tweet = Twitter('Just learned Python polymorphism!')
photo = Instagram('Sunset vibes ')
article = LinkedIn('Why OOP matters in 2024')

# The polymorphic calls - same function, different outputs
start(tweet) #  Tweet: 'Just learned Python polymorphism!' (280 chars max)
start(photo) #  Instagram Post: 'Sunset vibes ' +  filters
start(article) # LinkedIn Article: 'Why OOP matters in 2024' (Professional Mode)

# There's also a kind of polymorphism called inheritance-based polymorphism.

# In inheritance-based polymorphism, a parent class defines a method, and multiple child classes override that method in their own way. You can then call the same method on any child object, and it behaves differently depending on which child class it is.

class Animal:
   def speak(self):
       return 'Some generic sound'

class Cat(Animal):
   def speak(self):
       return 'A cat meows'

class Dog(Animal):
   def speak(self):
       return 'A dog barks woof woof'

class Monkey(Animal):
   def speak(self):
       return 'A monkey ooh ooh aah aah ooh ooh aah aah'
  
print(Cat().speak()) # A cat meows
print(Dog().speak()) # A dog barks woof woof
print(Monkey().speak()) # A monkey ooh ooh aah aah ooh ooh aah aah
print(Animal().speak()) # Some generic sound


# You can also take things further and do the calling in a list, then loop through the list to display what the speak() method returns for each:

animals = [Cat(), Dog(), Monkey()]

for animal in animals:
   print(animal.speak())

# Output:
# A cat meows
# A dog barks woof woof
# A monkey ooh ooh aah aah ooh ooh aah aah