# Delete a file

import os

# path = "write(1).txt"

# try:
#    os.remove(path)
# except FileNotFoundError:
#    print("That file was not found.")

# path2 = "empty_folder"

# try:
#    os.remove(path2)
#    os.rmdir(path2)
#    os.mkdir(path2) - how to make new folders
# except FileNotFoundError:
#    print("That file was not found.")
# except PermissionError:
#    print("You don't have permission to do that.")
# else:
#    print(path2 + " has been deleted.")

# path3 = os.mkdir("Path3Folder") # how to make new folders
path4 = "Path3Folder"
try:
#    os.remove(path2)
    os.rmdir(path4)
except FileNotFoundError:
    print("That file was not found.")
except PermissionError:
    print("You don't have permission to do that.")
else:
    print(path4 + " has been deleted.")