#!/usr/bin/env python
# coding: utf-8

# In[1]:


import duckdb

conn = duckdb.connect()


# In[ ]:


relation = conn.read_csv("../data/employees.csv")

# Create a table from the relation
conn.execute("CREATE TABLE employees AS SELECT * FROM relation")


# In[ ]:


query = """
SELECT
    job_title,
    AVG(salary) AS avg_salary
FROM
    employees
GROUP BY
    job_title
"""

conn.sql(query).df()
