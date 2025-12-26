# Write a Python program to skip 'banana' in a list using the continue
# statement. List1 = ['apple', 'banana', 'mango']

list=['apple', 'banana', 'mango']
for item in list:
    if item=='banana':
        continue
    print(item)