import seaborn as sns 
import numpy as np
import pandas as pd
import statistics as stats
df = pd.read_csv("Bestsellers with categories.csv")
print(df.columns)
print(df.head())
print(df.dtypes)
print(df.isnull())
Mean_Year = np.mean(df['Year'])
print(Mean_Year)
median_Year = np.median(df['Year'])
print("Median value of Year", median_Year)
median_Price = np.median(df['Price'])
print("Median value of Price", median_Price)
mode_Year = stats.mode(df['Year'])
print("Mode value of Year", mode_Year)
mode_Price = stats.mode(df['Price'])
print("Mode value of Price", mode_Price)
#Genre
#Year