count = 0

with open("sample.txt", "r") as file:
    for line in file:
        count += 1

print("Number of lines:", count)
