#Find the longest word in a sentence.

sentence = input("Enter a sentence: ")

# split sentence into words
words = sentence.split()

longest = ""

for w in words:
    if len(w) > len(longest):
        longest = w

print("The longest word is:", longest)
