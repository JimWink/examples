#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Help function

from decimal import Decimal


class Invoice:
    def __init__(self, client: str, total: Decimal):
        self.client = client
        self.total = total

    def __str__(self):
        return f"Invoice from {self.client} for {self.total}"


help(Invoice)


# In[ ]:


# Help function

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Invoice:
    def __init__(self, client: str, total: Decimal):
        self.client = client
        self.total = total

    def __str__(self):
        return f"Invoice from {self.client} for {self.total}"


help(Invoice)


# In[ ]:


NAME = "John"

help(NAME)


# In[ ]:


help(None)


# In[ ]:


def pay_invoice(invoice: Invoice):
    print(f"Paying invoice {invoice}")
    return invoice


help(pay_invoice(Invoice("John", Decimal("100.00"))))


# In[ ]:


help("builtin")


# In[ ]:


help(help)


# In[ ]:


help([1, 2, 3])
