# Understand the Problem
#  "Given a string, write an algorithm that returns a new string with the characters in reverse order."

# The first thing that you should do when you come across this type of problem is to read the description multiple times to make sure that you understand what it says. You may miss critical information if you skip this step or read it too fast.

# Break Down the Problem
# "What is the input?"

"What is the expected output?"

"How can I transform the input into the expected output?"
# In this problem, you can determine that the input is a string because the challenge starts with "Given a string...

# This initial analysis might seem a bit repetitive at first, but it's very helpful to make sure that you fully understand the requirements

# Plan with Pseudocode
# Pseudocode is a high-level description of the algorithm's logic that is general in nature, and is not based on any specific programming language.
# example:
# GET original_string

# SET reversed_string = ""

# FOR EACH character IN original_string:
#   ADD character TO THE BEGINNING OF reversed_string

# RETURN reversed_string

# Choose the Right Algorithm
# In a previous lesson, you learned about algorithmic complexity and why it is important to choose algorithms that are efficient in terms of time and space.
# For example, there are many different algorithms for sorting elements, but some of them are more efficient than others. Bubble sort, for example, is very inefficient for sorting large lists, while Quick Sort is usually more efficient.

# For our "Reverse a String" challenge, we could use any one of these three approaches, assuming that we are planning to implement our algorithm in Python:

# Using the extended slice syntax [::-1] to get a new reversed string.

# Looping over the characters from left to right and adding the new character to the beginning of the new string.

# Calling the reversed() function to get an iterator with all the characters in reverse order, and then the "".join() method to concatenate them back into a string.

# Consider Data Structures and Edge Cases

# Consider Data Structures and Edge Cases

# For example, in the "Reverse a String" challenge, an edge case would be taking an empty string as input. Are you handling this correctly? If not, consider the best way to handle this edge case and add it to your pseudocode.


# Implement, Test, and Refine Your Solution
