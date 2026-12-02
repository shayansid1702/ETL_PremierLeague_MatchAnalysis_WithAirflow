
import pandas as pd

# Read EPL dataset
df = pd.read_csv("data/PL_24-25.csv")

# Display first 5 records
print(df.head())

# Display all column names
print(df.columns.tolist())

# Dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Dataset dimensions
print("Shape:", df.shape)
