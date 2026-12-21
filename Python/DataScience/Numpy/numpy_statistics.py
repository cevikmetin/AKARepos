# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 10:50:42 2026

@author: metin
"""

import numpy as np

sales = np.array([120, 150, 90, 200, 175, 130, 220])

total_sales = np.sum(sales)

print("Total Sales:", total_sales)

average_sales = np.mean(sales)

print("Average Sales:", average_sales)

highest_sales = np.max(sales)
lowest_sales = np.min(sales)

print("Highest Sales:", highest_sales)
print("Lowest Sales:", lowest_sales)


variance = np.var(sales)
standard_deviation = np.std(sales)

print("Variance:", variance)
print("Standard Deviation:", standard_deviation)
print("==============================================")

sales = np.array([100, 120, 150, 180, 200, 250, 300])
average_sales = np.mean(sales)
print("Ortalama Satış:",average_sales)

highest_sales = np.max(sales)
lowest_sales = np.min(sales)
distance_sales= highest_sales-lowest_sales
print("En büyük satış en küçük satış farkı:",distance_sales)

distance_sales2=np.ptp(sales) #PeakToPeak
print("np.ptp(sales) EBEK(range) arasındaki fark kısayol : ",distance_sales2)

standard_deviation = np.std(sales)
print("Standart Sapma:",standard_deviation)

print("Mean: ",np.mean(sales))
print("Median: ",np.median(sales))

print("50 Perc:",np.percentile(sales, 50))
print("25 Perc:",np.percentile(sales, 25))
print("75 Perc:",np.percentile(sales, 75))
print("==============================================")
#Interqurtile Range (Çeyreklikler arası açıklık)
#Verilerin ortadaki %50'sine bakar. En küçük ve en büyük değerlerin etkisini büyük ölçüde dışarıda bırakır.
#Merkezi yayılımı anlamaya yardımcı olur 
numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80])

q1 = np.percentile(numbers, 25)
q3 = np.percentile(numbers, 75)

iqr = q3 - q1

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)