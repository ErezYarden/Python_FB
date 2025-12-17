# reduce() = apply a function to an iterable and reduces it a single cumulative value
#   It works by performing a function on the first two elements and repeats the process until 1 element remains
#
# reduce(function, iterable)

# letters = ["H", "E", "L", "L", "O"]

import functools

# word = functools.reduce(lambda x,y,: x+y , letters)
# print(word)

factorial = [5,4,3,2,1]
result = functools.reduce(lambda x,y,: x*y, factorial)
print(result)
