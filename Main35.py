# how to move a file

import os

source = "PythonFolder2"
destination = "/Users/erezyarden/Desktop/folder/PythonFolder2"

try:
    if os.path.exists(destination):
        print("There is already a file named" + source + " in the current directory.")
    else:
        os.replace(source, destination)
        print(source + " has been moved to " + destination)
except FileNotFoundError:
    print(source + " was not found.")

