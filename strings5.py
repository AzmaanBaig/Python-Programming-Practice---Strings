#Input a sentence and print each word on a new line.

sentence = input("Enter a sentence: ")

# splitting the sentence into words
words = sentence.split()

# printing each word on a new line
for w in words:
    print(w)