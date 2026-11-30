# An algorithm is a set of unambiguous instructions for solving a problem or carrying out a task.

# Key Characteristics of Algorithms:
# They cannot continue indefinitely. They must finish in a finite number of steps.

# Each step must be precise and unambiguous.

# Correctness and Efficiency
# If an algorithm is correct, the output for any valid input should match the expected output.
# Algorithm efficiency can be measured in terms of how long they take to run and how much space they require in memory to complete the task.

# Knowing an algorithm's efficiency is very important because it gives you an idea of how well it will perform as the input size grows.

# As the process grows in size and complexity, if the algorithm is not efficient enough to handle it, you might end up with a very slow computer program that may even crash the entire system.

# As the process grows in size and complexity, if the algorithm is not efficient enough to handle it, you might end up with a very slow computer program that may even crash the entire system.

# What Is Big O Notation?

# For example, checking if a number is even or odd will always take the same amount of time, regardless of the number itself.
def check_even_or_odd(number):
    if number % 2 == 0:
        return 'Even'
    else:
        return 'Odd'

print(check_even_or_odd(4))  # Output: Even
print(check_even_or_odd(7))

# Nested loops are a common example of algorithms whose running time is exactly quadratic. The inner loop performs n iterations for each of the n iterations of the outer loop, resulting in n² total iterations — a tight quadratic growth rate.

n = 4 #n²


for i in range(n):
    for j in range(n):
        print(f"I have {n} trillion rupiahs")