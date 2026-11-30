# Adding a Base Case
def recursive_countdown(number):
    if number < 1:
        return
    print(number)

recursive_countdown(5)

# Adding a Recursive Case
def recursive_countdown(number):
    if number < 1:
        return
    print(number)
    recursive_countdown(number - 1)

recursive_countdown(5)

# Changing the Order of Execution
def recursive_countdown(number):
    if number < 1:
        return
    recursive_countdown(number - 1)
    print(number)

recursive_countdown(5)


# What Is the Call Stack?
def recursive_countdown(number):
    print(f'Function call started for number: {number}')
    if number < 1:
        print('Base case reached')
        return
    print(f'Calling recursive_countdown with number: {number - 1}')
    recursive_countdown(number - 1)
    print(f'Function call completed for number: {number}')

recursive_countdown(3)


# Every recursive function needs a base case and a recursive case that moves toward it. When the base case returns, the earlier calls resume in last-in, first-out order.
# Every recursive function needs a base case and a recursive case that moves toward it. When the base case returns, the earlier calls resume in last-in, first-out order.

