#!/usr/bin/env python
# coding: utf-8

# In[1]:


x = 42
y = "hello"

print(vars())


# In[1]:


class Point2D:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y


point = Point2D(0, 0)
print(vars(point))


# In[3]:


class MyClass:
    def __init__(self):
        self.x = 42


obj = MyClass()
print(vars(obj))  # Output: {'x': 42}

# Add a new attribute
vars(obj)["y"] = "new attribute"
print(vars(obj))  # Output: {'x': 42, 'y': 'new attribute'}
print(obj.y)  # Output: new attribute


# In[2]:


import math

print(vars(math))
