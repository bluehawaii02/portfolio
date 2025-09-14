s = input("Enter a word:")

def is_palindrome(s):
    if s == s[::-1]:
        print(f"{s} is palindrome")
    else:
        print(f"{s} is not a palindrome")

is_palindrome(s)