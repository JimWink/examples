#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Example
a = 10
b = 20

print(dir())


# In[2]:


# dir with a custom class


class Invoice:
    def __init__(self, client: str, total: float):
        self.client = client
        self.total = total

    def __str__(self):
        return f"Invoice from {self.client} for {self.total}"


print(dir(Invoice))


# In[1]:


# dir with an instance of a class
class Invoice:
    def __init__(self, client: str, total: float):
        self.client = client
        self.total = total

    def __str__(self):
        return f"Invoice from {self.client} for {self.total}"


invoice_instance = Invoice("Alice", 200.00)

print(dir(invoice_instance))


# In[ ]:


# dir with a module

import math

print(dir(math))
print(dir("math"))


# In[3]:


# dir with a list

sample_list = [1, 2, 3]

print(dir(sample_list))


# In[4]:


# dir with a dictionary

sample_dict: dict[str, str | int] = {"key": "value", "number": 42}

print(dir(sample_dict))


# In[5]:


# dir with a string

sample_string = "Hello, World!"

print(dir(sample_string))


# In[ ]:


# dir with a function


def sample_function(x: int) -> int:
    return x * 2


print(dir(sample_function))


# In[ ]:


# dir on a built-in type

print(dir(int))


# In[ ]:


# Check the directory of None

print(dir(None))


# In[6]:


class Person:
    age: int

    def __init__(self):
        self.name = "Python"


obj = Person()
print(dir(obj))  # 'age' is not listed by dir() because it is not initialized yet


# In[ ]:


from collections.abc import Iterable


class Person:
    def __init__(self):
        self._age = "Hidden"

    def __dir__(self) -> Iterable[str]:  # Overriding __dir__ method
        return ["name"]


person = Person()
print(dir(person))


# In[ ]:


print(dir(None))


# In[ ]:


class Person:
    def __init__(self):
        self.name = "Arjan"


obj = Person()
obj.age = 25
print(dir(obj))
