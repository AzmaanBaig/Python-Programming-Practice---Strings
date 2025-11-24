#Check if a given string is a palindrome.

text = input("Enter a string: ")

# Remove spaces and make lowercase (optional for cleaner checking)
cleaned = text.replace(" ", "").lower()

if cleaned == cleaned[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")