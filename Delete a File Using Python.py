import os

name = input("Enter file name: ")

if os.path.isfile(name):
    os.remove(name)
    print("File deleted successfully")
else:
    print("File does not exist")
