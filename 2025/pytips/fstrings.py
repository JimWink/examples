#!/usr/bin/env python
# coding: utf-8

# # F-strings

# In[1]:


name = "Guido"
level = "advanced"
print(f"{name} is an {level} Python programmer!")


# Combine expressions directly:

# In[ ]:


age = 30
print(f"In 10 years, I will be {age + 10} years old.")


# Use f-strings to format numbers with precision or in human-readable formats.

# In[2]:


pi = 3.14159
print(f"Pi rounded to two decimals: {pi:.2f}")


# Add thousands separators:

# In[ ]:


large_number = 123456789
print(f"Large number with commas: {large_number:,}")


# Display percentages:

# In[ ]:


success_rate = 0.874
print(f"Success rate: {success_rate:.1%}")


# Use f-strings with `datetime` objects for cleaner formatting.

# In[3]:


from datetime import datetime

now = datetime.now()
print(f"Current date: {now:%Y-%m-%d}")
print(f"Current time: {now:%H:%M:%S}")


# Align text for neatly formatted outputs:

# In[4]:


name = "Python"
print(f"{name:<10} is left-aligned")  # Output: Python     is left-aligned
print(f"{name:>10} is right-aligned")  # Output:      Python is right-aligned
print(f"{name:^10} is centered")  # Output:   Python   is centered


# Dynamic width formatting:

# In[6]:


name = "Arjan"
width = 30
print(f"{name:^{width}}")


# F-strings support a debugging syntax that displays both the expression and its result.

# In[9]:


value = 42
print(f"{value=}")
