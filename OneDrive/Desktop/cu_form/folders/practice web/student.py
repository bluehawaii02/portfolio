"""students=[]
def add_student(name, age, tribe):
    student = {"name": name, "age": age, "tribe": tribe}
    students.append(student)
    print("Student added successfully")
def view_student():
    pass
def main():
 while True:
   print("Do you wish to add, view or delete a student?")"""
"""age=int(input("Enter your age: "))
x=int(input("please confirm your age: "))
if age==x:
    print(f"You are",age,"years old")
if age!=x:
    print("You are not",age,"years old")"""


newlist = [x for x in range(28) if x % 2==0]

print(newlist)
print("These are all the even numbers between 0 and 28")
