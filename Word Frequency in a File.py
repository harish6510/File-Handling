with open("sample.txt", "r") as file:
    data = file.read()

words = data.lower().split()
freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

for word, count in freq.items():
    print(word, ":", count)
