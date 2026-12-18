try:
    with open("sample.txt", "x") as file:
        print("File created successfully")

except FileExistsError:
    print("File already exists")
