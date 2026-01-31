# Innomatics_Research_labs_Internship-Test

# Food Delivery Data Analysis - Innomatics Research Labs Hackathon

This repository contains the analysis and solution for the **Innomatics Research Labs Advanced GenAI Internship Entrance Test (Hackathon)**. The project involves analyzing a simulated food delivery dataset to derive insights on user behavior, restaurant performance, and revenue trends.

## 📂 Project Structure
- **Innomatics_Solution.ipynb**: The Jupyter Notebook containing the Python code for data loading, preprocessing, merging, and analysis.
- **final_food_delivery_dataset.csv**: The final processed dataset created by merging `orders.csv`, `users.json`, and `restaurants.sql`.
- **README.md**: This documentation file.

## 📊 Dataset Overview
The analysis is based on three simulated data files:
1.  **orders.csv**: Transactional data containing order IDs, user IDs, restaurant IDs, dates, and amounts.
2.  **users.json**: User master data with demographic info (City, Membership Status).
3.  **restaurants.sql**: Restaurant master data containing cuisine types and ratings.

## 🛠️ Analysis Steps
1.  **Data Loading**: 
    - Parsed `CSV`, `JSON`, and `SQL` (INSERT statements) files into Pandas DataFrames.
2.  **Data Merging**:
    - Performed **Left Joins** to combine orders with user and restaurant details.
    - `orders.user_id` → `users.user_id`
    - `orders.restaurant_id` → `restaurants.restaurant_id`
3.  **Feature Engineering**:
    - Converted `order_date` to datetime objects.
    - Extracted "Quarter" from the order date.
    - Categorized ratings into ranges (e.g., 3.0-3.5, 4.6-5.0).
4.  **Exploratory Data Analysis (EDA)**:
    - Analyzed revenue distribution by city, cuisine, and membership.
    - Identified top-performing restaurants and high-value customers.

## 🔑 Key Insights & Results
- **Top City (Gold Members)**: Chennai generated the highest revenue from Gold members.
- **Most Profitable Cuisine**: Italian cuisine combined with Gold membership yielded the highest revenue.
- **High-Value Users**: Over 2,000 distinct users placed orders totaling more than ₹1000.
- **Seasonality**: Q3 (Jul-Sep) was the highest revenue-generating quarter.
- **Top Rated Restaurants**: Restaurants with a rating of 4.6-5.0 contributed the most to total revenue.

## 🚀 How to Run
1.  Clone this repository.
2.  Ensure `orders.csv`, `users.json`, and `restaurants.sql` are in the project directory.
3.  Open `Innomatics_Solution.ipynb` in Jupyter Notebook or Google Colab.
4.  Run all cells to generate the analysis and the final dataset.

   <img width="1899" height="868" alt="image" src="https://github.com/user-attachments/assets/a1beb5d2-1ff7-4e8e-b5de-b35deb1e1919" />

  Linkedin Post: https://www.linkedin.com/posts/bhuvaneshwari-rebba-650800280_datascience-python-dataanalytics-activity-7423271879836278784-srdT?utm_source=share&utm_medium=member_desktop&rcm=ACoAAER2Y5wBFQn-3KxbyzrMce3aWEi7zP3K_os


## 👤 Author
*Bhuvaneshwari Rebba*
bhuvaneshwaritsms010@gmail.com
