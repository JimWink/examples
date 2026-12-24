#!/usr/bin/env python
# coding: utf-8

# In[1]:


import httpx

response = httpx.get("https://api.github.com")
print(response.status_code)  # Output: 200
print(response.json())  # Output: Parsed JSON response


# Use `pandas` for data manipulation and analysis:

# In[3]:


import pandas as pd

data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
df = pd.DataFrame(data)
print(df)
# compute the mean of the Age column
print(df["Age"].mean())


# `numpy`: Numerical operations on large datasets.

# In[4]:


import numpy as np

array = np.array([1, 2, 3])
print(array * 2)


# `scikit-learn`: Machine learning algorithms.

# In[9]:


from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit([[1], [2], [3]], [1, 2, 3])
print(model.predict([[5]]))


# `matplotlib`: Plotting graphs and charts.

# In[10]:


import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [4, 5, 6])
plt.show()
