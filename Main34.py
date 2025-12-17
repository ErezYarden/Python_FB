# Copying a file
    # copyfile() = copies contents of a file
    # copy() = copyfile() + permission mode + destination can be a directory
    # copy2() = copy() + copies metadata (file's creation and modification times)

import os
# creating a file
# open("write.txt", "x")

# path = "/Users/erezyarden/Desktop/folder/FileMovers.txt"
# with open("write.txt", "w") as file:
#    file.write("This is my file and no one can change that!")

import shutil

shutil.copyfile("../write.txt", "/Users/erezyarden/Desktop/folder/WritingInPython.txt") # 2 arguments - source and destination
shutil.copy("../write.txt", "/Users/erezyarden/Desktop/folder/WritingInPython(1).txt") # 2 arguments - source and destination
shutil.copy2("../write.txt", "/Users/erezyarden/Desktop/folder/WritingInPython(2).txt") # 2 arguments - source and destination