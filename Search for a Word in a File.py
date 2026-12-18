word = input("Enter word to search: ")

with open("sample.txt", "r") as file:
    data = file.read()

words = data.lower().split()

if word.lower() in words:
    print("Word found")
else:
    print("Word not found")
