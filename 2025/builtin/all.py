#!/usr/bin/env python
# coding: utf-8

# In[1]:


empty_list: list[str] = []
all(empty_list)  # False


# In[2]:


mixed_list: list[int] = [1, 2, 0, 4, 5]
all(mixed_list)  # 0 is falsy


# In[3]:


mixed_list: list[int | None] = [1, 2, None, 4, 5]
all(mixed_list)  # None is falsy


# In[4]:


class IsEven:
    def __init__(self, value: int):
        self.value = value

    def __bool__(self):
        return self.value % 2 == 0


objects = [IsEven(1), IsEven(2), IsEven(0)]
all(objects)  # Output: False (the last object is falsy)


# In[5]:


class Cart:
    def __init__(self, items: list[str]):
        self.items = items

    def __len__(self):
        return len(self.items)


objects = [Cart(items=["a"]), Cart(items=["b"]), Cart(items=[])]
all(objects)  # the last object is falsy due to empty list


# In[8]:


class Cart:
    def __init__(self, items: list[str]):
        self.items = items

    def __len__(self):
        return len([item for item in self.items if item != "b"])

    def __bool__(self):
        return "a" not in self.items


objects = [Cart(items=["b"])]
all(objects)  # __bool__ seems to have higher priority than __len__


# In[11]:


non_empty_string = "hello"
empty_string = ""

print(f"non_empty_string is {all(non_empty_string)}")  # all characters are truthy
print(f"empty_string is {all(empty_string)}")  # empty iterable


# In[12]:


nested_list: list[list[int]] = [[1, 2], [3, 4], []]
all(
    nested_list
)  # the empty list is falsy in this case, since it does not recursively check the nested lists


# In[13]:


numbers = (x > 0 for x in range(1, 10))
print(all(numbers))  # all elements are > 0

gen_with_falsy = (x > 0 for x in range(-5, 5))
print(all(gen_with_falsy))  # -5 to -1 are falsy
