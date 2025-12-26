# Write a generator function that generates the first 10 even numbers.

def even_number():
    num=2
    for _ in range(10):
        yield num
        num=num+2
for n in even_number():
    print(n)        