# Write a Python program to find a specific string in the list using a simple 
# for loop and if condition.

List1 = ['apple', 'banana', 'mango'] 
serch_item="banana"
for fruit in List1:
    if fruit == serch_item:
        print(f"{serch_item} is found this list1")
        break
else:
    print(f"{serch_item} not found this item in list1")    