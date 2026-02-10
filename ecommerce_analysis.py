import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib

# Enable interactive plot window
matplotlib.use('TkAgg')

# 1. Processing the Dataset
try:
    # Reading the first 1000 rows to create a portable sample for GitHub
    full_df = pd.read_csv('data.csv', encoding='ISO-8859-1', nrows=1000)
    full_df.to_csv('data_sample.csv', index=False)
    print("Sample of 1000 rows created successfully as 'data_sample.csv'.")
    
    # Load the sample for analysis
    df = pd.read_csv('data_sample.csv')
except FileNotFoundError:
    print("Error: Original data.csv not found. Please ensure the Kaggle file is present.")

# 2. Data Cleaning
df.dropna(subset=['CustomerID'], inplace=True)
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

# 3. Feature Engineering: Total Price Calculation
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

# 4. Statistical Analysis: Revenue by Country (Sample Data)
country_revenue = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(5)

# 5. Visualization
plt.figure(figsize=(12, 6))
sns.set_style("whitegrid")
sns.barplot(x=country_revenue.index, y=country_revenue.values, palette='viridis')

# 6. Professional English Labels
plt.title('E-commerce Revenue Distribution - Sample Analysis', fontsize=15)
plt.xlabel('Country', fontsize=12)
plt.ylabel('Revenue ($)', fontsize=12)

plt.tight_layout()
plt.show()