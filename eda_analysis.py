import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# 1. Load the cleaned data (FIXED filename)
df = pd.read_csv("cleaned_zomato.csv")

print(df.columns)

# 2. Rename columns for easier access
df.rename(columns={
    'what_is_your_age?': 'age',
    'how_would_you_rate_your_experience?': 'rating'
}, inplace=True)

# Convert age to numeric (VERY IMPORTANT)
df['age'] = pd.to_numeric(df['age'], errors='coerce')

# -------------------------------
# BASIC INFO & RATING ANALYSIS
# -------------------------------
print("\n--- Dataset Summary ---")
print(df['rating'].describe())
print("\nTotal Responses:", len(df))

avg_rating = df['rating'].mean()
print("\nAverage Rating:", round(avg_rating, 2))

rating_count = df['rating'].value_counts().sort_index()

# -------------------------------
# LINEAR REGRESSION: Age vs Rating
# -------------------------------
reg_data = df[['age', 'rating']].dropna()

X = reg_data[['age']].values
y = reg_data['rating'].values

# Train model
model = LinearRegression()
model.fit(X, y)

# Sort for proper line plotting
sorted_idx = X.flatten().argsort()
X_sorted = X[sorted_idx]
y_sorted = y[sorted_idx]

# Predictions
y_pred = model.predict(X_sorted)

print("\n--- Regression Results ---")
print(f"Regression Slope (Trend): {model.coef_[0]:.4f}")
print(f"Intercept: {model.intercept_:.4f}")

# -------------------------------
# VISUALIZATIONS
# -------------------------------

# Plot 1: Rating Distribution
plt.figure(figsize=(8, 5))
rating_count.plot(kind='bar', edgecolor='black')
plt.title("Rating Distribution")
plt.xlabel("Rating (1-5)")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('rating_bar_chart.png')

# Plot 2: Linear Regression
plt.figure(figsize=(10, 6))
plt.scatter(X, y, alpha=0.6, label='Actual Data')
plt.plot(X_sorted, y_pred, linewidth=2,
         label=f'Regression Line (Slope: {model.coef_[0]:.4f})')
plt.title("Linear Regression: Age vs Rating")
plt.xlabel("Age")
plt.ylabel("Rating")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('linear_regression_plot.png')

# -------------------------------
# INSIGHTS
# -------------------------------
print("\n--- Final Insights ---")

if avg_rating >= 4:
    print("Customers are highly satisfied overall.")
elif avg_rating >= 3:
    print("Customers are moderately satisfied.")
else:
    print("Customers are not satisfied.")

if model.coef_[0] > 0:
    print(f"Positive Trend: Rating increases slightly with age ({model.coef_[0]:.2f} per year).")
else:
    print("Negative Trend: Older customers give slightly lower ratings.")

print("\nPlots saved as 'rating_bar_chart.png' and 'linear_regression_plot.png'")