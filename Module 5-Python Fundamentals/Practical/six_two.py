# Write a Python program that uses a custom iterator to iterate over a list of integers.




class MayItarator:
    def __init__(self,number):
        self.number = number
        self.index = 0

    def __iter__(self):
        return self

    def __next__ (self):
        if self.index >= len(self.number):
            raise StopIteration
        value = self.number[self.index] 
        self.index+=1
        return value

nums=[1,2,3,4,5]

for n in MayItarator(nums): 
    print(n)   

