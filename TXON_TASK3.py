
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
print("Libraries imported successfully.")
df = pd.read_csv('Sample - Superstore.csv', encoding='latin1')
df.head()
print(df.head())
print("Data set shape",df.shape)
print("Column Names")
print(df.columns)
print("Data types")
print(df.dtypes)
print("Dataset information")
print(df.info())
print("Missing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())
print(df.describe())
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print(df[['Order Date', 'Ship Date']].dtypes)
df['Profit Ratio'] = df['Profit'] / df['Sales']

print(df[['Sales', 'Profit', 'Profit Ratio']].head())

category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar')

plt.title('Total Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.show()

df['Month'] = df['Order Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(12,5))
monthly_sales.plot(kind='line', marker='o')

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

plt.figure(figsize=(8,5))

plt.hist(df['Sales'], bins=30)

plt.title('Sales Distribution')
plt.xlabel('Sales')
plt.ylabel('Frequency')
plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(x='Category', y='Profit', data=df)

plt.title('Profit Distribution by Category')
plt.xlabel('Category')
plt.ylabel('Profit')
plt.show()

# Chart 1: Sales by Category
# Technology has the highest total sales,
# while Office Supplies has the lowest.

# Chart 2: Monthly Sales Trend
# Monthly sales fluctuate throughout the year.
# November and December show strong sales.

# Chart 3: Sales Distribution
# Most transactions have relatively low sales values.
# A few transactions have very high sales values.

# Chart 4: Profit by Category
# Profit varies across categories.
# Outliers indicate some transactions with unusually high or low profits.