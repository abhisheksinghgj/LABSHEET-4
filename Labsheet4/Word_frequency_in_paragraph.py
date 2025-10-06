text = input("Enter paragraph: ")
words = text.split()
freq = {}
for w in words:
    if w in freq: freq[w] += 1
    else: freq[w] = 1
print("Word frequency:", freq)
