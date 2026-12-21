# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 01:02:00 2026

@author: metin
"""
import numpy as np 
print(""" ===== Lesson02 NumPy Basics =====""")

daily_sales = np.array([1200, 1500, 1800, 950, 2200, 1750, 2500])

print("Daily Sales:", daily_sales)

print("Total Sales:", daily_sales.sum())
print("Average Sales:", daily_sales.mean())
print("Highest Sales:", daily_sales.max())
print("Lowest Sales:", daily_sales.min())
print("Standard Deviation:", daily_sales.std())

print("============================================")

print("Boolean Masking")
above_average = daily_sales > daily_sales.mean()

print(above_average)

print(daily_sales[above_average])

print("============================================")

"""Practice"""
grades = np.array([72, 85, 90, 64, 78, 95, 58])

print("Average Grade:", grades.mean())
print("Highest Grade:", grades.max())
print("Standard Deviation:",grades.std())

above_seventy=grades>70
print(grades[above_seventy])

updated_grades= np.clip(grades+10 , 0,100) 
"""np.clip(list,min,max)degerleri arasında kalmasını sağlar.""" 
""""list adından sonra artırma yapılabilir"""
"""grades+10 orjinal listeyi değiştirmez."""
"""===np.clip kendi başına listeyi yine değiştirmez."""
"""grades listesini yeni bir değişkene atayarak kalıcı değişiklik yapabiliriz."""
print("Original:",grades)
print("Updated Array,:" , updated_grades )