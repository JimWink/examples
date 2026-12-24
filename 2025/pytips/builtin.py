#!/usr/bin/env python
# coding: utf-8

# You can use `enumerate` to loop through an iterable while keeping track of the index

# In[ ]:


items = ["apple", "banana", "cherry"]
for index, item in enumerate(items, start=1):
    print(f"{index}: {item}")


# Then there’s zip, which combines two or more iterables element-wise, creating tuples:

# In[ ]:


names = ["Alice", "Bob", "Charlie"]
scores = [85, 90, 95]
for name, score in zip(names, scores):
    print(f"{name}: {score}")


# `any` and `all` are also quite useful:

# In[1]:


numbers = [1, 0, 3, 0]
print(any(numbers))  # Output: True (at least one non-zero)
print(all(numbers))  # Output: False (not all are non-zero)


# `map` transforms an iterable by applying a function to each element:

# In[2]:


numbers = [1, 2, 3, 4]
squares = map(lambda x: x**2, numbers)
print(list(squares))


# Use `filter` to select elements based on a condition:

# In[ ]:


numbers = [10, 15, 20, 25, 30]
divisible_by_10 = filter(lambda x: x % 10 == 0, numbers)
print(list(divisible_by_10))


# Use `reversed` to reverse an iterable without modifying it.

# In[3]:


items = ["apple", "banana", "cherry"]
for item in reversed(items):
    print(item)


# Did you know `min` and `max` also work with custom keys?

# In[4]:


words = ["apple", "banana", "cherry"]
longest_word = max(words, key=len)
print(f"The longest word is {longest_word} with {len(longest_word)} characters.")
