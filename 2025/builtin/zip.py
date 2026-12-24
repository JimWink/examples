#!/usr/bin/env python
# coding: utf-8

# In[ ]:


names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

print(dict(zip(names, scores)))


# In[ ]:


a = [1, 2, 3]
b = ["a", "b"]

print(list(zip(a, b)))


# In[ ]:


a = [1, 2, 3]
b = ["a", "b", "c"]

zipped = zip(a, b)
a.append(4)
b.append("d")

print(list(zipped))


# In[ ]:


# Iterate over two lists simultaneously
a = [1, 2, 3]
b = ["x", "y", "z"]

for num, char in zip(a, b):
    print(f"{num} -> {char}")


# In[ ]:


keys = ["id", "name", "age"]
values: list[str | int] = [101, "Alice", 25]

print(dict(zip(keys, values)))


# In[ ]:


zipped = [(1, "a"), (2, "b"), (3, "c")]
unzipped = list(zip(*zipped))


# In[ ]:


from itertools import count

a = count(1)  # Infinite iterator
b = ["x", "z", "y"]  # Finite iterable

print(list(zip(a, b)))  # Output: [(1, 'x'), (2, 'y'), (3, 'z')]


# In[ ]:


a = [1, 2, 3]
b = ["a", "b", "c"]
c: list[bool | None] = [True, False, None]

print(list(zip(a, b, c)))


# In[ ]:


a = [1, 2, 3]
b = ("x", "y", "z")
c: set[bool | None] = {True, False, None}

print(list(zip(a, b, c)))
