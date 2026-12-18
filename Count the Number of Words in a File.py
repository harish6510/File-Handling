with open("sample.txt", "r") as file:
    data = file.read()

words = data.split()
count = 0

for word in words:
    count += 1

print("Number of words:", count)
