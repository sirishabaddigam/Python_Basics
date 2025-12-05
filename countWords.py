# Count words from a text file
with open("sample.txt", "r") as f:
    text = f.read()

words = text.split()
print("Word Count:", len(words))
