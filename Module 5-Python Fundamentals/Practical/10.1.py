# Write a Python program to apply the map() function to square a list of numbers.

num=[1,2,3,4,5]
square=list(map(lambda x:x**2,num))
print("original list",num)
print("square list",square)