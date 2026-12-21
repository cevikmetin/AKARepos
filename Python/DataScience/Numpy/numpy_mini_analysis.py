# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 12:36:46 2026

@author: metin
"""
import numpy as np

sales = np.array([120, 150, 135, 180, 200,
                  175, 160, 190, 145, 500])
# "500" Outlier (aykırı değer)
print("Satış verileri:", sales)

# Temel istatistikler
total_sales = np.sum(sales)
average_sales = np.mean(sales)
maximum_sales = np.max(sales)
minimum_sales = np.min(sales)

# Yayılım ölçüleri
std_sales = np.std(sales)
median_sales = np.median(sales)

# Çeyrek değerler
q1 = np.percentile(sales, 25)
q3 = np.percentile(sales, 75)

iqr = q3 - q1

# Sonuçlar
print("Toplam satış:", total_sales)
print("Ortalama satış:", average_sales)
print("En yüksek satış:", maximum_sales)
print("En düşük satış:", minimum_sales)
print("Standart sapma:", std_sales)
print("Medyan:", median_sales)
print("IQR:", iqr)