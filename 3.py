# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 20:58:25 2025

@author: Meet
"""

import matplotlib.pyplot as plt

languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22.2, 17.6, 8.8, 8, 7.7, 6.7]
plt.bar(languages, popularity)
plt.xlabel("Languages")
plt.ylabel("Popularity")
plt.title("Programming Languages Popularity")
plt.show()