# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 18:16:28 2026

@author: metin
"""

import numpy as np
import pandas as pd
import matplotlib
import seaborn as sns
import sklearn

print("###################################")
# Check installed libraries
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Seaborn:", sns.__version__)
print("Scikit-learn:", sklearn.__version__)

print("###################################")

print("Python ile Veri Bilimi")
print("----------------------")

steps=["Ask a question",
       "Collect Data",
       "Clean Data",
       "ExploreData",
       "Build A Model",
       "Explain the Results",
       "Change Data"
       ]
for step in steps:
    print(step)
print("===============================================")
# Daily Sales Analysis

daily_sales = [1200, 1500, 1800, 950, 2200, 1750, 2500]

print(daily_sales)
total_sales = sum(daily_sales)
number_of_days = len(daily_sales)
average_sales = total_sales / number_of_days

print("Total Sales:", total_sales)
print("Number of Days:", number_of_days)
print("Average Sales:", average_sales)
print("Highest Sales:", max(daily_sales))
print("Lowest Sales:", min(daily_sales))
print("===============================================")
daily_sales.extend([3500,3600,3300])
print(daily_sales)
total_sales = sum(daily_sales)
number_of_days = len(daily_sales)
average_sales = total_sales / number_of_days

print("Total Sales:", total_sales)
print("Number of Days:", number_of_days)
print("Average Sales:", average_sales)
print("Highest Sales:", max(daily_sales))
print("Lowest Sales:", min(daily_sales))
while True:
    a= int(input("Sorgulamak istediğiniz değerin sıra numarasını giriniz:\n "
                 "(programdan çıkmak için -1 girebilirsiniz.) "))

    if (a==-1):
        break
    if (a>len(daily_sales)):
        print(f"Büyük bir rakam girdiniz.Kayıtlara göre Maksimum Gün bilgisi: {len(daily_sales)}")
    elif (a<-1 or a==0):
        print(f"Negatif Değerler VE '0' Yanlış Sonuç verir. Lütfen {len(daily_sales)} kadar giriniz.")
    else:
        if (daily_sales[a-1]> average_sales ):
            print(f"""{a}.günde satış miktarı: {daily_sales[a-1]}
                  Ortalama Satış Miktarı: {average_sales:.2f}
                  Ortalamanın üstünde.""")
         
        elif(daily_sales[a-1]< average_sales):
            print(f"""{a}.günde satış miktarı: {daily_sales[a-1]}
                  Ortalama Satış Miktarı: {average_sales}
                  Ortalamanın Altında
                  """)
          
        else:
            print("Ortalamaya Eşit.")
print("===============================================")


