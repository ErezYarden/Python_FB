# **kwargs = Parameter that will pack all arguments into a dictionary
#            Useful so that functions can accept a varying amount of keyword arguments

def hello(**kwargs):
#    print("Hello " + kwargs['first'] + " " + kwargs['last'] + "!")
    print("Hello", end= " ")
    for key,value in kwargs.items():
        print(value, end=" ")
    print("!")

hello(title="Mr.",first="Erez",middle="Roy", last="Yarden")