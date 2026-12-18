old = input("Enter old word: ")
new = input("Enter new word: ")

with open("sample.txt", "r") as file:
    data = file.read()

if old in data:
    data = data.replace(old, new)

    with open("sample.txt", "w") as file:
        file.write(data)

    print("Content replaced successfully")
else:
    print("Word not found")
