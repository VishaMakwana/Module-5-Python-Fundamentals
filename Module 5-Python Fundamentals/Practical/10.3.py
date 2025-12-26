# • Write a Python program that filters out even numbers using the filter() function.

nu=[1,2,3,4,5,6,7,8,9,10]

even=list(filter(lambda x: x % 2 == 0,nu))

print("original list",nu)
print("filter",even)