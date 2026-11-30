# What Is Object-Oriented Programming, and How Does Encapsulation Work?

# Object-oriented programming, also known as OOP, is a programming style in which developers treat everything in their code like a real-world object.

# Creating Classes and Objects
class ClassName:
   def __init__(self, attribute):
       self.attribute = attribute

   def method_name(self):
       pass # method logic

# Here's an example of a class that uses the __init__ special method to initialize the brand and color attributes whenever an object is created using the class:

class Car:
   def __init__(self, brand, color):
       self.brand = brand
       self.color = color

# create two objects from the Car class
car1 = Car('Toyota', 'red')
car2 = Car('Lambo', 'green')

print('Car 1 Brand:', car1.brand) # Car 1 Brand: Toyota
print('Car 1 Color:', car1.color) # Car 1 Color: red

print('Car 2 Brand:', car2.brand) # Car 2 Brand: Lambo
print('Car 2 Color:', car2.color) # Car 2 Color: green

# What Is Encapsulation?
# Object-oriented programming has four key principles that help you organize and manage code effectively:
# 1 encapsulation, 2 inheritance, 3 polymorphism, 4 and abstraction.

# Encapsulation is the bundling of the attributes and methods of an object into a single unit, the class

# Using a Single Underscore Prefix

# Let's say you want to track a wallet balance. You want to allow people to deposit or withdraw money from the wallet, but no one should be able to tamper with the balance directly.
# In that case, you can make deposit() and withdraw() public methods, and you hide the balance under the _balance attribute:


class Wallet:
   def __init__(self, balance):
       self._balance = balance # For internal use by convention

   def deposit(self, amount):
       if amount > 0:
           self._balance += amount # Add to the balance safely

   def withdraw(self, amount):
       if 0 < amount <= self._balance:
           self._balance -= amount # Remove from the balance safely

# Using a Double Underscore Prefix
# # While a single underscore prefix is a convention signaling that an attribute is intended for internal use, prefixing an attribute with a double underscore triggers a mechanism called name mangling. Python automatically renames the attribute behind the scenes (for example, __balance becomes _Wallet__balance). This is not a strict security lockdown, but rather a safeguard to prevent accidental name collisions, especially if the class is extended by subclasses later on. It makes outside access harder by accident, but it does not strictly prevent it.
# class Wallet:
#    def __init__(self, balance):
#        self.__balance = balance # Private attribute

#    def deposit(self, amount):
#        if amount > 0:
#            self.__balance += amount # Add to the balance safely

#    def withdraw(self, amount):
#        if 0 < amount <= self.__balance:
#            self.__balance -= amount # Remove from the balance safely

# account = Wallet(500)
# print(account.__balance) # AttributeError: 'Wallet' object has no attribute '__balance'

# To get the current value of __balance, you can define a get_balance method. For example:

class Wallet:
   def __init__(self, balance):
       self.__balance = balance

   def deposit(self, amount):
       if amount > 0:
           self.__balance += amount

   def withdraw(self, amount):
       if 0 < amount <= self.__balance:
           self.__balance -= amount
  
   def get_balance(self):
       return self.__balance


acct_one = Wallet(100)
acct_one.deposit(50)
print(acct_one.get_balance()) # 150

acct_two = Wallet(450)
acct_two.withdraw(28)
print(acct_two.get_balance()) # 422

acct_two.deposit(150)
print(acct_two.get_balance()) # 572

# Defining Private Methods
# You can also define a private __validate method to check if every deposit or withdrawal amount is a positive number:
class Wallet:
   def __init__(self):
       self.__balance = 0

   def __validate(self, amount):
       if amount <= 0:
           raise ValueError('Amount must be positive')

   def deposit(self, amount):
       self.__validate(amount)
       self.__balance += amount

   def withdraw(self, amount):
       self.__validate(amount)
       if amount > self.__balance:
           raise ValueError('Insufficient funds')
       self.__balance -= amount

   def get_balance(self):
       return self.__balance

acct_one = Wallet()
acct_one.deposit(3)
print(acct_one.get_balance()) # 3

acct_one.deposit(50)
print(acct_one.get_balance()) # 53

acct_one.deposit(-4)  # ValueError: Amount must be positive
acct_one.withdraw(-8) # ValueError: Amount must be positive
acct_one.withdraw(58) # ValueError: Insufficient funds