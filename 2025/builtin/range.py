#!/usr/bin/env python
# coding: utf-8

# In[ ]:


for i in range(10):  # Exclusive of 10
    print(i)


# In[ ]:


for i in range(-10, 10):  # Exclusive of upper bound, inclusive of lower bound
    print(i)


# In[ ]:


for i in range(
    -10, 10, 20
):  # Exclusive of upper bound, inclusive of lower bound, step of 2
    print(i)


# In[ ]:


my_range = range(10)

print(type(my_range))  # range(0, 10)


# In[ ]:


from collections.abc import Sequence

print(issubclass(range, Sequence))  # Pylance even complains about this, but it's true


# In[ ]:


my_range = range(10)


print(f"Fetching the first element: {my_range[0]}")
print(f"Fetching the last element: {my_range[-1]}")
print(f"Fetching the second element: {my_range[1]}")
print(f"Length of the range: {len(my_range)}")
print(f"Index of 5: {my_range.index(5)}")
print(f"Count of 5: {my_range.count(5)}")
print(f"Slice of the range: {my_range[2:5]}")  # This returns a range object
print(f"Slice of the range: {my_range[2:5:2]}")  # This returns a range object
print(f"Reversed range: {list(reversed(my_range))}")
print(f"min of the range: {min(my_range)}")
print(f"max of the range: {max(my_range)}")


# In[ ]:


from sys import getsizeof


my_range = range(0, 20, 2)
my_list = list(my_range)

print(getsizeof(my_range))
print(getsizeof(my_list))


# In[ ]:


r = range(10, 0, -2)
print(list(r))


# In[ ]:


r = range(10, 20, -2)
print(list(r))


# In[ ]:


import sys

# sys.maxsize on most platforms is 2**63 - 1 (for 64-bit systems)
large_range = range(-sys.maxsize, sys.maxsize)

try:
    print(len(large_range))
except OverflowError as e:
    print(e)  # Output: cannot fit 'int' into an index-sized integer
