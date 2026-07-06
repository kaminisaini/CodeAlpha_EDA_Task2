import pandas as pd

# Load dataset
df = pd.read_csv("iris.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nSummary Statistics:")
print(df.describe())

print("\nColumn Names:")
print(df.columns)

print("\nVariety Count:")
print(df["variety"].value_counts())