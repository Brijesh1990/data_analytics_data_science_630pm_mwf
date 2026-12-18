import matplotlib.pyplot as plt 
import statistics
import pandas as pd 
import openpyxl
# read a excel content
df=pd.read_excel("products.xlsx", engine="openpyxl", sheet_name="products", header=3)
print(df)
print(df.columns)

# calculate all data 
print("Max sale price :",df['Total sale Revenue'].max())
print("Min sale price :",df['Total sale Revenue'].min())
print("Total sum of sale price :",df['Total sale Revenue'].sum())