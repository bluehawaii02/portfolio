import numpy as np

n=input("Enter a number: ")   #ask the user for a number to work with
array=np.array([int(i) for i in str(n)]) #convert the number to an array of integers
print(array)
w=np.sum(array)
print(w)