# Lambda functions = functions written in 1 line using Lambda keyword
#                    accepts any number of arguments, but only has 1 expression
#                    (similar to a shortcut) Important memory
#                    (useful if needed for a short period of time, throw-away)
#
# V How to type a lambda function V
# lambda parameters: expression

# def double(x):
#    return x * 2

# print(double(5))

double = lambda x:x * 2 # one parameter lambda function
print(double(10))

multiply = lambda x,y:x*y # two parameter lambda function
print(multiply(6,7))

add = lambda x,y,z:x+y+z # three parameter lambda function
print(add(5,6,7))

full_name = lambda first_name,last_name:first_name+' '+last_name # string parameter lambda function
print(full_name("Erez","Yarden"))

age_check = lambda age:True if age>=18 else False # lambda function for boolean expressions
print(age_check(22))

