#Count occurrences of a specific character in a string.

text = input("Enter a string: ")
char = input("Enter the character to count: ")

count = 0

for c in text:
    if c == char:
        count += 1

print("Occurrences of", char, "=", count)
