# str.format() = Optional method that gives users
#                more control when displaying output

animal = "cow"
item = "moon"

# print("The " + animal + " jumped over the " + item + "!")
# print("The {} jumped over the {}!".format("cow", "moon"))

# print("The {} jumped over the {}!".format(animal, item))

# {} = format fields, and they work in chronological order
#       but with a number inside the {} they become positional arguments

# print("The {1} jumped over the {0}!".format(animal, item))

# print("The {animal} jumped over the {item}!".format(animal="cow",item="moon"))
#       keyword arguments also work in string formatting

#       You can also use the same keyword argument multiple times

# print("The {animal} also jumped over another {animal}!".format(animal="cow",item="moon"))

# text = "The {} jumped over the {}."

# print(text.format(animal, item ))

name = "Erez"

# print("Hello my name is {}".format(name))
# print("Hello my name is {:10}. Nice to meet you".format(name)) # Adds padding
# print("Hello my name is {:<10}. Nice to meet you".format(name)) # Adds left padding
# print("Hello my name is {:>10}. Nice to meet you".format(name)) # Adds right padding
# print("Hello my name is {:^10}. Nice to meet you".format(name)) # Adds central padding

# number = 3.14159

# print("The number Pi is {}".format(number))
# print("The number Pi is {:.3f}".format(number)) # rounds to disclosed number of decimal points

number = 1000

print("The number is {:,}".format(number)) # adds a comma to the number
print("The number is {:b}".format(number)) # writes the number out in binary
print("The number is {:o}".format(number)) # writes the number in octal
print("The number is {:x}".format(number)) # writes the number in hexadecimal
print("The number is {:e}".format(number)) # writes the number in scientific notation


