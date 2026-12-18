import matplotlib.pyplot as plt
import pandas as pd 
import openpyxl
import statistics

# create a to read excelsheet
print("===================Read Excel Data===========================")
df=pd.read_excel("expense.xlsx", engine="openpyxl")
print(df) 
# calculate all data of excel in python 
print("Maximum Expense Data :",df["Total"].max())
print("Minimum Expense Data :",df["Total"].min())
print("Total Expense Data :",df["Total"].sum())
print("Average Expense Data :",df["Total"].mean())
print("Median Expense Data :",statistics.median(df["Total"]))
print("Mode Expense Data :",statistics.mode(df["Total"]))

# categories wise sum of expense price 
print("=================category wise sum===========================")
categories_wise=df.groupby("Category")["Total"].sum()
print(categories_wise)