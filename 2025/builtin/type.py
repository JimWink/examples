#!/usr/bin/env python
# coding: utf-8

# In[ ]:


print(f"Type of 42 is {type(42)}")
print(f"Type of 3.14 is {type(3.14)}")
print(f"Type of 'hello' is {type('hello')}")
print(f"Type of [1, 2, 3] is {type([1, 2, 3])}")
print(f"Type of {{'key': 'value'}} is {type({'key': 'value'})}")


# In[ ]:


class MyClass:
    pass


obj = MyClass()
print(type(obj))  # Output: <class '__main__.MyClass'>


# In[2]:


# Dynamically create a class
DynamicClass = type(
    "DynamicClass", (object,), {"attr": 42, "method": lambda self: "hello"}
)

# Create an instance of the dynamically created class
instance = DynamicClass()
print(instance.attr)  # Output: 42
print(instance.method())  # Output: 'hello'
print(type(instance))  # Output: <class '__main__.DynamicClass'>


# In[3]:


class Parent:
    pass


class Child(Parent):
    pass


obj = Child()

print(type(obj) is Parent)  # Output: False (because it's specifically a Child)
print(isinstance(obj, Parent))  # Output: True (Child is a subclass of Parent)


# In[4]:


print(f"len is of type {type(len)}")
print(f"zip is of type {type(zip)}")


# In[ ]:


class A:
    def method(self):
        return "Class A"


class B:
    def method(self):
        return "Class B"


obj = A()
print(obj.method())  # Output: Class A

# Dynamically reassign the class
obj.__class__ = B
print(obj.method())  # Output: Class B
