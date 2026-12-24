#!/usr/bin/env python
# coding: utf-8

# In[3]:


celsius = [0, 10, 20, 30]
fahrenheit = list(map(lambda c: (c * 9 / 5) + 32, celsius))
print(fahrenheit)


# In[4]:


strings = ["python", "map", "function"]
uppercased = list(map(str.upper, strings))
print(uppercased)


# In[5]:


result = map(int, ["1", "2", "3"])  # At this point, nothing is computed.
print(type(result))  # Now the computation is done and the result is printed.
print(list(result))  # The result is a list of integers: [1, 2, 3]


# In[5]:


list1 = [1, 2, 3]
list2 = [4, 5]
result = list(map(lambda x, y: x + y, list1, list2))

print(result)


# In[8]:


# Less readable:
list(map(lambda x: x**2, [1, 2, 3]))
# More readable:
[x**2 for x in [1, 2, 3]]


# In[6]:


# Two lists representing numbers and their exponents
bases = [2, 3, 4]
exponents = [3, 2, 1]


# Function that takes two arguments and raises the base to the power of the exponent
def power(base: float, exp: float) -> float:
    return base**exp


# Applying the function to both lists in parallel
result = map(power, bases, exponents)

# Convert the result to a list and print
print(list(result))
