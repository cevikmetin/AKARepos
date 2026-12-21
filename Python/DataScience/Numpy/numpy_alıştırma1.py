# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

#NumPy alıştırma1 

import numpy as np;

values= np.random.randint(1,100,size=50)
print("Rastgele Sayılar:" ,values)

average_value=np.mean(values)
print("Ortalama Değer: ",average_value)

median_value= np.median(values)
print("Median Değer: ", median_value)

std_value= np.std(values)
print("Standart Sapma: ", std_value)

even_numbers=values[values%2==0]
even_numbers=np.sort(even_numbers).copy()
print("Çift Sayılar: ", even_numbers)
all_Even=len(even_numbers) 
print(f"Toplam Çift Sayı adedi:{all_Even} tane")