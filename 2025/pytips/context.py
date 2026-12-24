#!/usr/bin/env python
# coding: utf-8

# File operations are one of the most common uses of context managers.

# In[1]:


with open("example.txt", "r") as file:
    content = file.read()
    print(content)


# Context managers can help manage external connections like databases, ensuring they close properly.

# In[5]:


import sqlite3

with sqlite3.connect("example.db") as conn:
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")
    cursor.execute("INSERT INTO users (id, name) VALUES (1, 'Alice')")
    conn.commit()
    cursor.execute("SELECT * FROM users")
    print(cursor.fetchall())
# The connection is automatically closed at the end of the block.


# You can create your own context manager using generators with `@contextmanager`.

# In[19]:


import time
from contextlib import contextmanager


@contextmanager
def timer():
    start = time.time()
    yield
    end = time.time()
    print(f"Elapsed time: {end - start:.2f} seconds")


# Usage:
with timer():
    total = sum(range(10_000_000))
    print(f"Sum computed: {total}")


# For more complex scenarios, implement the `__enter__` and `__exit__` methods directly in a class.

# In[20]:


class CustomResource:
    def __enter__(self):
        print("Resource acquired")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource released")


with CustomResource() as resource:
    print("Using the resource")
