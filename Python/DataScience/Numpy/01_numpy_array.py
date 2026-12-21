# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 14:36:06 2026

@author: metin
"""

import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)

print("Type:", type(numbers))

print("Dimension:", numbers.ndim) #Dizi boyutu

print("Shape:", numbers.shape)

print("Size:", numbers.size) #Toplam ELeman sayısı

print("Data Type:", numbers.dtype)

print("Multiply:", numbers * 2) #Tüm elemanlara çarpma işlemi uyg. 

print("Add:", numbers + 10) # Tüm elemanlara toplama işlemi

"""Array: [10 20 30 40 50]
Type: <class 'numpy.ndarray'>
Dimension: 1
Shape: (5,)
Size: 5
Data Type: int64
Multiply: [ 20  40  60  80 100]
Add: [20 30 40 50 60] """
print("#######################################")
print(numbers[0]) # indexing
print(numbers[2])
print(numbers[-1])

numbers[1] = 100

print(numbers)
print("#######################################")
numbers = np.array([10, 20, 30, 40, 50, 60])

print(numbers[1:4]) # array slicing işlemi
print(numbers[:3])
print(numbers[2:]) 
print(numbers[::2]) #stepping (adımlama) 

print("#######################################")
numbers = np.array([10, 25, 40, 55, 70, 85])

print(numbers > 50) #Bool Çıktı verir   
print(numbers[numbers > 50]) #Koşulu sağlayan elemanları gösterir
print("#######################################")
numbers = np.array([10, 25, 40, 55, 70, 85])

print(numbers[numbers >= 40])
print(numbers[numbers < 50])
print(numbers[(numbers > 20) & (numbers < 70)])

print("#######################################")
"""Python'da normal koşullarda and ve or kullanırken 
NumPy dizilerinde eleman bazlı mantıksal işlemler için:
Operatör	Anlamı
&	VE (AND)
|	VEYA (OR)
~	DEĞİL (NOT)"""
print("#######################################")
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(matrix)
print("Dimension:", matrix.ndim)
print("Shape:", matrix.shape)
print("Size:", matrix.size)
# 2 boyut (3,3) size=9
print("#######################################")

# 3 Boyulu Matris (Array  görünümü içinde array var dikkat [[]])
cube = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])
print("Cube Ndim:",cube.ndim)   # 3
print("cube.shape:", cube.shape)  # (2, 2, 3)
# 2 - Katman sayısı
# 2: Her katmandaki satır sayısı
# 3: Her satırdaki sütun sayısı

"""Boyut	Shape sıralaması
1D	(Sütun/eleman)
2D	(Satır, Sütun)
3D	(Katman, Satır, Sütun)
4D	(Dış eksen, Katman, Satır, Sütun)"""

print("#######################################")
data = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8],
    [9, 10]
])

print("Sütun ortalamaları:", data.mean(axis=0))
print("Satır ortalamaları:", data.mean(axis=1))

print("#######################################")
numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120])

matrix = numbers.reshape(3, 4) #(satır,sütun)

print(matrix)
print("#######################################")
matrix = np.array([
    [5, 10, 15],
    [20, 25, 30],
    [35, 40, 45]
])

flat_array = matrix.flatten() #Dönüştürme yapar, flatten yeni bi dizi oluşturarak sonuç verir.
print(flat_array)
print("#######################################")