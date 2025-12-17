# Thread = a flow of execution. Like a separate order of instructions.
#                       However, each thread takes a turn running to achieve concurrency
#                       GIL = (Global Interpreter Lock)
#                       Allows only one thread to hold the control of the Python interpreter at any one time
#
# cpu bound = program/task spends most of its time waiting for internal events (CPU intensive)
#           use multiprocessing
#
# io bound = program/task spends most of its time waiting for external events (user input, web scraping)
#           use multithreading
#

import threading
import time
# Now going to be creating a program that involves multithreading

def eat_breakfast():
    time.sleep(3)
    print("You ate breakfast")

def drink_coffee():
    time.sleep(4)
    print("You drank coffee")


def study():
    time.sleep(5)
    print("You finish studying")

x = threading.Thread(target=eat_breakfast, args=()) # optionally you can add more arguments with , args = ____
x.start()

y = threading.Thread(target=drink_coffee, args=())
y.start()

z = threading.Thread(target=study, args=())
z.start()

x.join()
y.join()
z.join()


# eat_breakfast()
# drink_coffee()
# study()

# at first, these tasks were completed sequentially and not concurrently
# so multiple threads were added, now they run concurrently instead of sequentially

print(threading.active_count()) # The mainthread does not wait for other functions before it runs
print(threading.enumerate()) # The mainthread is in charge of running the main part of our program
print(time.perf_counter()) # Counts how long in seconds until the mainthread runs

