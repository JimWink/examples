#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Create a slice object
my_slice = slice(1, 5, 2)

# Use the slice object
numbers = [0, 1, 2, 3, 4, 5, 6]
print(numbers[my_slice])


# Using `slice` with strings:

# In[2]:


text = "Hello, Python!"
substring = slice(7, 13)
print(text[substring])


# `slice()` becomes even more powerful when working with multi-dimensional arrays or dataframes.

# In[3]:


import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

row_slice = slice(1, 3)
col_slice = slice(0, 2)

print(matrix[row_slice, col_slice])
