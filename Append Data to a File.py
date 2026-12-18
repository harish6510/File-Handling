data = input("Enter content to append: ")

with open("sample.txt", "a") as file:
    file.write("\n" + data)

print("Data appended successfully")
