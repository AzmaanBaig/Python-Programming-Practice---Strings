#Input a string and count vowels, consonants, digits, and spaces.

text = input("Enter a string: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0

for char in text:
    if char.isdigit():
        digits += 1
    elif char == " ":
        spaces += 1
    elif char.lower() in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)

