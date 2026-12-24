#!/usr/bin/env python
# coding: utf-8

# In[ ]:


empty_list: list[int] = []
print(any(empty_list))  # Output: False


# In[ ]:


mixed_values: list[str | int | list[int] | None] = [0, "", [], 5, None]
print(any(mixed_values))  # 5 is truthy


# In[ ]:


non_empty_string = "hello"
empty_string = ""

print(f"non_empty_string is {any(non_empty_string)}")  # all characters are truthy
print(f"empty_string is {any(empty_string)}")  # empty iterable


# In[ ]:


numbers = [-1, 0, -3, 4, -5]
print(any(x > 0 for x in numbers))


# In[ ]:


def infinite_sequence():
    i = 0
    while True:
        i += 1
        yield i


# `any()` stops after finding the first truthy value
# This will run forever, because all values are positive
print(any(x < -1 for x in infinite_sequence()))

print(any(x > 10 for x in infinite_sequence()))


# In[ ]:


def infinite_sequence():
    i = 0
    while True:
        i += 1
        yield i


# `any()` stops after finding the first truthy value
print(any(x > 10 for x in infinite_sequence()))
