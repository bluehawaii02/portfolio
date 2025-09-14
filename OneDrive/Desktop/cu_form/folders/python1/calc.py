"""
print("welcome to my calculator.")

firstnumb = int(input("please enter your first number: "))
operator = input("please enter an operator between( + - / *): ")
seccondnumb = int(input("please enter your seccond number: "))

if operator == "+": #we are currently adding numbers
    print(firstnumb + seccondnumb)
elif operator == "-":
    print(firstnumb - seccondnumb)
elif operator == "*":
    print(firstnumb * seccondnumb)
elif operator == "/":
    print(firstnumb / seccondnumb)
else:
    print("invalid operator. choose a valid operator please
"""

# adding strings(, or +)
# adding strings and numbers give error
# checking and changing data type type(), 
# quotes in strings
# string indexing
# length func
# finding words in strings using (in)


# list[], tuple(),dictionary{key:value}, set{}
"""
name = "quinton"
age = "40"

print(type(age))

age = int(age)

print(type(age))

age = float(age)

print(type(age))

print(age)

text = "he told me 'not to go home' and he also told me 'not to call them' "

print(text)

password = ["bananas", "milk"]

print(password[5])

print(len(password))

x = "geovault"

print(type(x))
"""

#input("enter your name:")

# two numbers, operation 
'''
one = int(input("enter your first number: "))
two = int(input("enter your second number: "))

operator = input("enter an operator(+): ")

print(one + two)
'''
# ==, >=, <=, !=, <, >
# if....else
# example age checker-adult or minor
# quiz 50% pass or fail
'''
gender = input("what is your gender: ")

if gender == "male":
    print("male")
elif gender == "female":
    print("woman")
elif gender == "transgender":
    print("transgender")
else:
    print("invalid gender")
'''

# modulus
# string slicing from-to(b[st:sp])
#                from(b[st:])
#                to(b[:sp])
# negative (b[-st:-sp])   
# modifying strings b.upper, b.lower, b.strip, b.replce("","") ,b.split("")
# f-string  
# -=, +=,    
