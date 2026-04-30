# -------------------------------
# DATA CLEANING - ZOMATO DATASET
# -------------------------------

import pandas as pd

# Load dataset
df = pd.read_csv("Zomato Customer Survey.csv")

# 1. Show basic info
print("Initial Data Info:")
print(df.info())

# 2. Remove duplicates
df = df.drop_duplicates()
print("\nDuplicates removed")

# 3. Handle missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

df = df.dropna()

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# -------------------------------
# CITY CLEANING (YOUR LOGIC ADDED)
# -------------------------------

city_col = 'Which City Do you live In ?'

# Variations you found
variations = [
    'Chattrapti Sambhajinagar', 'Sambhjinagar', 'Sambhaji nagar',
    'Sambhaji Nagar', 'Chhatrapati sambhajinager', 'Chh. Sambhajinagar',
    'Ch. Sambhajinagar', 'Chhatrapati Sambhajinagar', 'Chh.Sambhajinagar',
    'Chh sambhajinagar'
]

# Apply cleaning
df[city_col] = (
    df[city_col]
    .astype(str)
    .str.strip()
    .replace(variations, 'Chhatrapati Sambhajinagar')
    .str.title()
)

print("\nCity values after cleaning:")
print(df[city_col].unique())

# -------------------------------
# OTHER CLEANING (YOUR ORIGINAL)
# -------------------------------

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Convert data types
if 'rating' in df.columns:
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

if 'order_value' in df.columns:
    df['order_value'] = pd.to_numeric(df['order_value'], errors='coerce')

if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Standardize text
if 'food_type' in df.columns:
    df['food_type'] = df['food_type'].str.lower()

if 'city' in df.columns:
    df['city'] = df['city'].str.title()

# Remove invalid ratings
if 'rating' in df.columns:
    df = df[(df['rating'] >= 1) & (df['rating'] <= 5)]

# -------------------------------
# SAVE FILE
# -------------------------------
df.to_csv("cleaned_zomato.csv", index=False)

print("\nData cleaning completed. File saved as 'cleaned_zomato.csv'")