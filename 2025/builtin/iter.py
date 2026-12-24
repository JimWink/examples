#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# List
my_list = [1, 2, 3]
iterator = iter(my_list)

print(next(iterator))  # Output: 1
print(next(iterator))  # Output: 2
print(next(iterator))  # Output: 3

# Raises StopIteration when no more elements are left
try:
    print(next(iterator))
except StopIteration:
    print("End of iterator")


# In[ ]:


string = "hello"
iterator = iter(string)

print(next(iterator))  # Output: h
print(next(iterator))  # Output: e


# In[3]:


def read_input():
    return input("Enter something: ")


# Iterator stops when "STOP" is entered
iterator = iter(read_input, "STOP")

for value in iterator:
    print(f"You entered: {value}")


# In[ ]:


class Counter:
    def __init__(self, start: int, end: int):
        self.current = start
        self.end = end

    def __iter__(self):
        return self  # Returns itself as the iterator

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        self.current += 1
        return self.current - 1


# Create a Counter iterator
counter = Counter(1, 5)
for number in counter:
    print(number)
# Output: 1 2 3 4 5


# In[4]:


def generator():
    for i in range(3):
        yield i


gen = generator()
iterator = iter(gen)

print(next(iterator))  # Output: 0
print(next(iterator))  # Output: 1


# In[9]:


with open("example.txt") as file:
    for line in iter(file.readline, "#"):
        print(line.strip())


# In[8]:


from functools import partial

with open("example.txt", "rb") as f:
    chunk_size = 1024
    for chunk in iter(partial(f.read, chunk_size), b""):
        print(chunk)
