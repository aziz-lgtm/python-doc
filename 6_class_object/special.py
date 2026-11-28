
# Why Custom Classes Need Special Methods
# Here's what happens without special methods:
class Book:
   def __init__(self, title, pages):
       self.title = title
       self.pages = pages

book1 = Book("Built Wealth Like a Boss", 420)
book2 = Book("Be Your Own Start", 420)

try:
    print(len(book1))
except TypeError:
    print("TypeError: object of type 'Book' has no len()")
print(str(book1)) # <__main__.Book object at 0x102ed2900>
print(book1 == book2) # False even though they have the same number of pages


# len(book1) raises a TypeError because Python doesn't know how to get the length of your book object without __len__(). Handling the exception allows the remaining code to execute.

# str(book1) printed something like <__main__.Book object at 0x102ed2900> because that's the default representation when you don't use __str__()

# book1 == book2 resulted in False because Python just checks if both objects are the same in memory, not by content.

# Defining Your Own Special Methods
# Here's how you can define your own __len__(), __str__(), and __eq__() special methods to make working with objects created from the Book class easier: 
class Book:
   def __init__(self, title, pages):
       self.title = title
       self.pages = pages

   def __len__(self):
       return self.pages

   def __str__(self):
       return f"'{self.title}' has {self.pages} pages"

   def __eq__(self, other):
       return self.pages == other.pages
  
book1 = Book("Built Wealth Like a Boss", 420)
book2 = Book("Be Your Own Start", 420)

print(len(book1)) # 420
print(len(book2)) # 420
print(str(book1)) # 'Built Wealth Like a Boss' has 420 pages
print(str(book2)) # 'Be Your Own Start' has 420 pages
print(book1 == book2) # True
print(book1 is book2) # False

# A Shopping Cart Example

# Another example is a shopping cart where you do the following:

# Add items to the cart

# Remove items from the cart

# Get the number of items in the cart

# Check what items are in the cart

# Check if a specific item is in the cart

# Return or display an item at a specific index in the cart

# While you might have a method that adds items to the cart and removes certain items from the cart, you can create special methods for all the other functionality:

# __len__() to get the length of the items in the cart

# __iter__() to loop through the items in the cart so you can see them

# __contains__() to check if a specific item is in the cart

# __getitem__() to return or display an item at a specific index in the cart

# Here's an example of a Cart class with these user-defined methods and special methods:

class Cart:
   def __init__(self):
       self.items = []

   def add(self, item):
       self.items.append(item)

   def remove(self, item):
       if item in self.items:
           self.items.remove(item)
       else:
           print(f'{item} is not in cart')

   def list_items(self):
       return self.items

   def __len__(self):
       return len(self.items)

   def __getitem__(self, index):
       return self.items[index]

   def __contains__(self, item):
       return item in self.items

   def __iter__(self):
       return iter(self.items)

# And here's how you can use them:
cart = Cart()
cart.add('Laptop')
cart.add('Wireless mouse')
cart.add('Ergo keyboard')
cart.add('Monitor')



for item in cart:
   print(item, end=' ') # Laptop Wireless mouse Ergo keyboard Monitor

print(len(cart)) # 4
print(cart[3]) # Monitor

print('Monitor' in cart) # True
print('banana' in cart) # False

cart.remove('Ergo keyboard')

print(cart.list_items()) # ['Laptop', 'Wireless mouse', 'Monitor']

cart.remove('banana') # banana is not in cart