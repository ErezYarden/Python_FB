# scope = The region that a variable is recognized
#         A variable is only available from inside the region it is created
#         A global and locally scoped versions of a variable can be created

name = "Erez"     # global scope (available inside and outside of functions)

def display_name():
    # name = "Yarden"     # local scope (only available inside this function)
#   if I skip the local scope python will automatically take the global scope for this variable too
    name = "Yarden"       # local scope (only available inside this function)
    print(name)

display_name()
print(name)
