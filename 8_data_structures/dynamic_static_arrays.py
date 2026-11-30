# How Do Dynamic Arrays Differ from Static Arrays?

# What Are Static Arrays?
# Static arrays have a fixed size. They store elements in adjacent memory locations.

# What Are Dynamic Arrays?
# Dynamic arrays are more flexible because they can grow or shrink automatically while the program is running.
# Dynamic Arrays in Python
numbers = [3, 4, 5, 6]

# Accessing and Modifying Elements
numbers[0]  # 3
numbers[1]  # 4
numbers[2]  # 5
numbers[3]  # 6

numbers[2] = 16

numbers.append(7)

numbers.insert(3, 15)

numbers.pop(2)

# Choosing Between Static and Dynamic Arrays
# In general, you should use static arrays when you know the number of elements in advance and you need to access them frequently, and use dynamic arrays when the number of elements is unknown or variable over time.

# You should always consider the tradeoff between the simplicity of static arrays and the flexibility of dynamic arrays. They are both helpful for specific use cases and scenarios. Being able to choose the best one for a given problem is part of the problem-solving skills that you will gradually develop with practice.
