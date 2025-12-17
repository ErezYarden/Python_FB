# Higher Order Functions = A Function that Either
#                          1. Accepts a Function as an argument
#                                           or
#                          2. Returns a function
#                          (In Python, Functions are also treated as objects)

# def loud(text):
#    return text.upper()

# def quiet(text):
#    return text.lower()

# def hello(func):
#    text = func("Hello")
#    print(text)

# hello(loud)
# hello(quiet)

def divisor(x):
    def dividend(y):
        return y/x
    return dividend

divide = divisor(2)
print(divide(10))