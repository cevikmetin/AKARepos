# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 10:30:48 2026

@author: metin
"""

import numpy as np

numbers = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

flat_numbers = numbers.flatten()

print("Original array:")
print(numbers)
print("Numbers Boyutu: ",numbers.ndim)
print("flat_numbers Boyutu: ",flat_numbers.ndim)
print("Eleman Sayısı:", flat_numbers.size)

print("============================================")

numbers = np.array([10, 20, 30, 40])

flat = numbers.flatten()
rav = numbers.ravel()

flat[0] = 999
print("flat:",numbers)

rav[1] = 888 # yapılan değişiklik numbers dizisini orinalinde değiştirir.
print("rav:",numbers)
print("============================================")
##copy() yeni kopyasını olş. ve view() dijital görünümünü paylaşır değişiklikler yansır.
numbers = np.array([10, 20, 30, 40])

copied_numbers = numbers.copy()

copied_numbers[0] = 999
print("copy()")
print("Original:", numbers)
print("Copy:", copied_numbers)
print("-----------------------------")
print("view()")
view_numbers = numbers.view()

view_numbers[0] = 999

print("Original:", numbers)
print("View:", view_numbers)