with open("sample.txt", "r") as file:
    data = file.read()

count = 0

for ch in data:
    count += 1

print("Number of characters:", count)
