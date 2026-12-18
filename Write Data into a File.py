data = input("Enter content: ")

with open("sample.txt", "w") as file:
    file.write(data)

print("Data written successfully")
