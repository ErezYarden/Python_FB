# Writing in a file

import os

path = "/Users/erezyarden/Desktop/folder/FileMovers.txt"

text = "Hey everybody!\nThis is my next file editing\nI am a god!"

with open(path, "w") as file:
    file.write(text)


with open(path) as file:
    print(file.read())