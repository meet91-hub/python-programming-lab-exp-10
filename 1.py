# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 20:57:12 2025

@author: Meet
"""

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, marker='o')
plt.xlabel("X-Axis (Numbers)")
plt.ylabel("Y-Axis (Double of X)")
plt.title("Line Graph in Python")
plt.show()