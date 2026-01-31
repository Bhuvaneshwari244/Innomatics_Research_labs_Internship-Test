import pandas as pd
import json
import re

# 1. Load Data
orders = pd.read_csv('orders.csv')

with open('users.json', 'r') as f:
    users = pd.DataFrame(json.load(f))

# Parse SQL file
with open('restaurants.sql', 'r') as f:
    sql_content = f.read()

restaurant_data = []
pattern = re.compile(r"VALUES\s*\((\d+),\s*'([^']*)',\s*'([^']*)',\s*([\d.]+)\);")
matches = pattern.findall(sql_content)

for match in matches:
    restaurant_data.append({
        'restaurant_id': int(match[0]),
        'restaurant_name_sql': match[1], # Renamed to avoid collision with orders.csv name
        'cuisine': match[2],
        'rating': float(match[3])
    })
restaurants = pd.DataFrame(restaurant_data)

# 2. Merge Data
# Left join orders with users
merged_df = pd.merge(orders, users, on='user_id', how='left')
# Left join with restaurants
merged_df = pd.merge(merged_df, restaurants, on='restaurant_id', how='left')

# Convert date
merged_df['order_date'] = pd.to_datetime(merged_df['order_date'], format='%d-%m-%Y')

# Save Final Dataset
merged_df.to_csv('final_food_delivery_dataset.csv', index=False)

# --- Analysis for MCQs ---

# Q1: Highest revenue from Gold members by City
print("Q1:", merged_df[merged_df['membership'] == 'Gold'].groupby('city')['total_amount'].sum().idxmax())

# Q2: Cuisine with highest Average Order Value (AOV)
print("Q2:", merged_df.groupby('cuisine')['total_amount'].mean().idxmax())

# Q3: Distinct users with > 1000 total order value
user_totals = merged_df.groupby('user_id')['total_amount'].sum()
print("Q3:", (user_totals > 1000).sum())

# Q4: Rating range with highest revenue
def get_rating_range(r):
    if 3.0 <= r <= 3.5: return '3.0-3.5'
    elif 3.6 <= r <= 4.0: return '3.6-4.0'
    elif 4.1 <= r <= 4.5: return '4.1-4.5'
    elif 4.6 <= r <= 5.0: return '4.6-5.0'
merged_df['rating_range'] = merged_df['rating'].apply(get_rating_range)
print("Q4:", merged_df.groupby('rating_range')['total_amount'].sum().idxmax())

# Q5: Highest AOV for Gold members by City
print("Q5:", merged_df[merged_df['membership'] == 'Gold'].groupby('city')['total_amount'].mean().idxmax())

# Q6: Cuisine with lowest distinct restaurants
print("Q6:", merged_df.groupby('cuisine')['restaurant_id'].nunique().idxmin())

# Q7: Percentage of orders by Gold members
print("Q7:", round((len(merged_df[merged_df['membership'] == 'Gold']) / len(merged_df)) * 100))

# Q8: Specific check for restaurant options
options = ["Grand Cafe Punjabi", "Grand Restaurant South Indian", "Ruchi Mess Multicuisine", "Ruchi Foods Chinese"]
stats = merged_df[merged_df['restaurant_name'].isin(options)].groupby('restaurant_name').agg(
    count=('order_id', 'count'),
    avg=('total_amount', 'mean')
)
print("Q8 Stats:\n", stats)
# Look for count < 20

# Q9: Revenue by Membership + Cuisine
print("Q9:\n", merged_df.groupby(['membership', 'cuisine'])['total_amount'].sum().sort_values(ascending=False).head())

# Q10: Highest revenue Quarter
merged_df['quarter'] = merged_df['order_date'].dt.quarter
print("Q10:", merged_df.groupby('quarter')['total_amount'].sum().idxmax())