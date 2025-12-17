# if __name__ = '__main__'
#
######################################################

# - A (if name = main) module can run as a standalone program
# - Or (if name = main) module can be imported and used by other modules

# Python Interpreter sets "special variables", one of which is '__name__'
# Python will assign the '__name__' variable a value of '__main__' if it's the initial module being run

def hello():
    print("Hello!")


if __name__ == '__main__':
    hello()
