# 🍔 Food Delivery Data Analysis | Innomatics Research Labs Internship Test

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" />
  <img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Data%20Analysis-EDA-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Data%20Cleaning-Preprocessing-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Data%20Integration-CSV%20%7C%20JSON%20%7C%20SQL-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/Data%20Merging-Left%20Join-purple?style=flat-square" />
  <img src="https://img.shields.io/badge/Feature%20Engineering-Date%20Extraction-yellow?style=flat-square" />
  <img src="https://img.shields.io/badge/Business%20Analytics-Insights-informational?style=flat-square" />
  <img src="https://img.shields.io/badge/Aggregation-GroupBy-red?style=flat-square" />
</p>

**Key Skills:** Python Programming | Pandas | Data Manipulation | CSV, JSON & SQL Data Integration | Data Cleaning | Data Merging | Left Joins | Feature Engineering | Datetime Processing | Exploratory Data Analysis (EDA) | GroupBy Operations | Aggregation | Revenue Analysis | Customer Segmentation | Business Insights

---

## 📌 1. Project Overview

This project was completed as part of the **Innomatics Research Labs Advanced GenAI Internship Entrance Test (Hackathon)**.

The objective was to analyze a simulated food delivery dataset and extract meaningful business insights about customer behaviour, restaurant performance, membership categories, cuisine preferences, and revenue trends.

The project integrates information from three different data sources:

- **CSV:** Food delivery order transactions.
- **JSON:** Customer information.
- **SQL:** Restaurant information.

Python and Pandas are used to load, clean, merge, process, and analyze the data.

The final output is a consolidated food delivery dataset that supports business analysis and helps answer analytical questions.

### 🎯 Project Objectives

- Load data from CSV, JSON, and SQL sources.
- Understand the structure and characteristics of each dataset.
- Extract restaurant information from SQL INSERT statements.
- Merge multiple datasets using common identifiers.
- Perform data transformation and feature engineering.
- Analyze revenue across cities, cuisines, and membership categories.
- Identify high-value customers and top-performing restaurants.
- Analyze quarterly revenue trends.
- Generate business insights from the processed dataset.

---

## 🧠 2. Understanding Data Analytics

Data Analytics is the process of collecting, cleaning, transforming, analyzing, and interpreting data to discover useful information and support business decisions.

It helps organizations understand historical performance, identify patterns, measure business outcomes, and make informed decisions.

### Types of Data Analytics

| Type | Explanation | Example |
|---|---|---|
| Descriptive Analytics | Explains what happened | Total revenue generated |
| Diagnostic Analytics | Explains why something happened | Why revenue decreased |
| Predictive Analytics | Estimates what may happen | Forecasting future orders |
| Prescriptive Analytics | Suggests what action to take | Recommending promotional strategies |

### Analytics Used in This Project

This project primarily focuses on **Descriptive Analytics** and **Diagnostic Analysis**.

Examples:

- Finding the city generating the highest revenue from Gold members.
- Identifying the cuisine with the highest average order value.
- Comparing revenue across membership and cuisine combinations.
- Identifying the highest revenue-generating quarter.

---

## 📂 3. Dataset Description

The project uses three simulated datasets representing different parts of a food delivery platform.

### 3.1 Orders Dataset – CSV

File: `orders.csv`

Contains transactional information about customer orders.

Example fields:

- `order_id`
- `user_id`
- `restaurant_id`
- `order_date`
- `total_amount`

**Purpose:** Provides information about customer transactions and order amounts.

### 3.2 Users Dataset – JSON

File: `users.json`

Contains customer master information.

Example fields:

- `user_id`
- `city`
- `membership`

**Purpose:** Provides customer demographic and membership information.

### 3.3 Restaurants Dataset – SQL

File: `restaurants.sql`

Contains restaurant master information.

Example fields:

- `restaurant_id`
- Restaurant name
- `cuisine`
- `rating`

**Purpose:** Provides restaurant details, cuisine categories, and ratings.

### Dataset Integration

| Dataset | File Format | Information |
|---|---|---|
| Orders | CSV | Transaction and order details |
| Users | JSON | Customer and membership details |
| Restaurants | SQL | Restaurant and cuisine details |

The three datasets are integrated into one consolidated dataset for analysis.

---

## 🔄 4. End-to-End Project Workflow

The project follows a structured data analytics workflow:

1. Problem Understanding
2. Data Collection
3. Data Loading
4. Data Understanding
5. Data Extraction
6. Data Cleaning and Transformation
7. Data Merging
8. Feature Engineering
9. Exploratory Data Analysis
10. Business Question Analysis
11. Insight Generation
12. Exporting the Final Dataset

---

## 🛠️ 5. Technologies and Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| JSON | Reading customer data |
| Regular Expressions | Extracting structured information from SQL text |
| Jupyter Notebook | Interactive analysis |
| SQL | Restaurant data source format |

### Important Python Libraries

```python
import pandas as pd
import json
import re
```

**Pandas:** Used to create DataFrames, merge datasets, group records, calculate revenue, and analyze results.

**JSON:** Used to load structured customer information from a JSON file.

**Regular Expressions (`re`):** Used to identify and extract restaurant records from SQL INSERT statements.

---

## 📥 6. Data Loading and Ingestion

Data ingestion is the process of collecting and importing data from different sources into an environment where it can be processed and analyzed.

This project reads data from CSV, JSON, and SQL files.

### 6.1 Loading CSV Data

```python
import pandas as pd

orders = pd.read_csv('orders.csv')
```

`read_csv()` loads the CSV file into a Pandas DataFrame.

### 6.2 Loading JSON Data

```python
import json

with open('users.json', 'r') as f:
    users = pd.DataFrame(json.load(f))
```

The JSON file is loaded using Python's `json` module and converted into a DataFrame.

### 6.3 Reading SQL Data

```python
with open('restaurants.sql', 'r') as f:
    sql_content = f.read()
```

The SQL file is read as text before extracting restaurant records.

The project uses regular expressions to identify values inside SQL `INSERT` statements.

---

## 🔍 7. SQL Data Extraction Using Regular Expressions

Regular Expressions (RegEx) are patterns used to identify and extract specific text structures.

In this project, RegEx is used to extract restaurant information from SQL statements.

Example:

```python
import re

pattern = re.compile(
    r"VALUES\s*\((\d+),\s*'([^']*)',\s*'([^']*)',\s*([\d.]+)\);"
)

matches = pattern.findall(sql_content)
```

### Understanding the Pattern

| Pattern | Meaning |
|---|---|
| `VALUES` | Matches the SQL VALUES keyword |
| `\s*` | Matches optional whitespace |
| `\d+` | Matches one or more digits |
| `([^']*)` | Captures text inside single quotes |
| `[\d.]+` | Matches numeric values such as restaurant ratings |
| `()` | Capturing group |

The extracted values are converted into structured records and stored in a Pandas DataFrame.

```python
restaurant_data = []

for match in matches:
    restaurant_data.append({
        'restaurant_id': int(match[0]),
        'restaurant_name_sql': match[1],
        'cuisine': match[2],
        'rating': float(match[3])
    })

restaurants = pd.DataFrame(restaurant_data)
```

This approach is suitable for the specific SQL INSERT structure used in the project. It is not a general-purpose SQL parser.

---

## 🔗 8. Data Merging and Integration

Data merging combines information from multiple datasets using common columns.

In this project, the three datasets are connected using their identifiers.

### 8.1 Understanding Left Join

A Left Join returns all records from the left DataFrame and matching records from the right DataFrame.

If a matching record does not exist in the right DataFrame, the corresponding columns contain missing values.

### 8.2 Merging Orders and Users

The common column is `user_id`.

```python
merged_df = pd.merge(
    orders,
    users,
    on='user_id',
    how='left'
)
```

This combines order transactions with customer details.

### 8.3 Merging Restaurant Information

The common column is `restaurant_id`.

```python
merged_df = pd.merge(
    merged_df,
    restaurants,
    on='restaurant_id',
    how='left'
)
```

This adds restaurant names, cuisine types, and ratings to the order records.

### Data Integration Flow

```text
orders.csv
    |
    | user_id
    v
users.json
    |
    | restaurant_id
    v
restaurants.sql
    |
    v
Consolidated DataFrame
    |
    v
final_food_delivery_dataset.csv
```

### Why Merge Datasets?

Merging makes it possible to analyze transactions together with customer and restaurant information.

For example, the original orders dataset alone may not provide enough information to analyze revenue by city or cuisine. Combining it with user and restaurant details makes those analyses possible.

---

## 📅 9. Data Transformation and Feature Engineering

Feature Engineering is the process of creating or transforming variables to make data more useful for analysis.

### 9.1 Datetime Conversion

The `order_date` column is converted into a Pandas datetime format.

```python
merged_df['order_date'] = pd.to_datetime(
    merged_df['order_date'],
    format='%d-%m-%Y'
)
```

**Why is datetime conversion important?**

- Enables date-based filtering.
- Supports monthly and quarterly analysis.
- Makes it possible to identify seasonal patterns.
- Allows date components to be extracted.

### 9.2 Extracting Quarter

The quarter is extracted from the order date.

```python
merged_df['quarter'] = merged_df['order_date'].dt.quarter
```

The quarter values are:

| Quarter | Months |
|---|---|
| Q1 | January – March |
| Q2 | April – June |
| Q3 | July – September |
| Q4 | October – December |

Quarterly analysis helps identify seasonal revenue trends.

### 9.3 Creating Restaurant Rating Categories

The project groups restaurant ratings into ranges.

```python
def get_rating_range(r):
    if 3.0 <= r <= 3.5:
        return '3.0-3.5'
    elif 3.6 <= r <= 4.0:
        return '3.6-4.0'
    elif 4.1 <= r <= 4.5:
        return '4.1-4.5'
    elif 4.6 <= r <= 5.0:
        return '4.6-5.0'

merged_df['rating_range'] = merged_df['rating'].apply(
    get_rating_range
)
```

This transforms continuous rating values into categorical groups.

**Business purpose:** It helps compare revenue generated by restaurants across different rating categories.

---

## 📊 10. Exploratory Data Analysis (EDA)

Exploratory Data Analysis is the process of examining a dataset to understand its structure, distributions, patterns, and relationships.

EDA helps identify meaningful trends before drawing business conclusions.

### Common Pandas EDA Methods

| Method | Purpose |
|---|---|
| `head()` | Displays the first five records |
| `tail()` | Displays the last five records |
| `shape` | Returns the number of rows and columns |
| `info()` | Shows column names and data types |
| `describe()` | Generates descriptive statistics |
| `isnull().sum()` | Checks missing values |
| `nunique()` | Counts unique values |
| `value_counts()` | Counts category occurrences |
| `groupby()` | Groups records by one or more columns |
| `sort_values()` | Sorts data based on values |

### Business Dimensions Analyzed

- City
- Membership
- Cuisine
- Restaurant rating
- Restaurant name
- Customer ID
- Order date
- Quarter
- Total order amount

---

## 💰 11. Business Analysis and Key Questions

The project answers business questions using Pandas filtering, grouping, aggregation, and sorting operations.

### 11.1 Highest Revenue from Gold Members by City

**Business Question:** Which city generated the highest revenue from Gold membership customers?

```python
gold_revenue = (
    merged_df[merged_df['membership'] == 'Gold']
    .groupby('city')['total_amount']
    .sum()
)

gold_revenue.idxmax()
```

**Result:** Chennai generated the highest revenue from Gold members.

**Business Insight:** Chennai represents an important revenue-generating market for the Gold membership segment.

### 11.2 Cuisine with the Highest Average Order Value

**Business Question:** Which cuisine category has the highest Average Order Value?

```python
cuisine_aov = (
    merged_df.groupby('cuisine')['total_amount']
    .mean()
)

cuisine_aov.idxmax()
```

**Concept – Average Order Value (AOV):**

AOV measures the average amount spent per order.

\[
AOV = \frac{\text{Total Revenue}}{\text{Total Number of Orders}}
\]

**Business Insight:** Comparing AOV across cuisines helps identify categories associated with higher customer spending per order.

### 11.3 High-Value Customers

**Business Question:** How many distinct users placed orders with a combined value greater than ₹1,000?

```python
user_totals = (
    merged_df.groupby('user_id')['total_amount']
    .sum()
)

(user_totals > 1000).sum()
```

**Result:** More than 2,000 distinct users had total order values exceeding ₹1,000.

**Business Insight:** Identifying high-value customers can help businesses design loyalty programs and personalized marketing campaigns.

### 11.4 Rating Range Generating the Highest Revenue

**Business Question:** Which restaurant rating range generated the highest revenue?

```python
rating_revenue = (
    merged_df.groupby('rating_range')['total_amount']
    .sum()
)

rating_revenue.idxmax()
```

**Result:** Restaurants rated between 4.6 and 5.0 contributed the highest revenue.

**Business Insight:** Higher-rated restaurants represented an important revenue-generating segment in this dataset.

### 11.5 Highest AOV for Gold Members by City

```python
gold_city_aov = (
    merged_df[merged_df['membership'] == 'Gold']
    .groupby('city')['total_amount']
    .mean()
)

gold_city_aov.idxmax()
```

This identifies the city with the highest average order value among Gold members.

### 11.6 Cuisine with the Lowest Number of Distinct Restaurants

```python
cuisine_restaurants = (
    merged_df.groupby('cuisine')['restaurant_id']
    .nunique()
)

cuisine_restaurants.idxmin()
```

The `nunique()` method counts unique restaurant identifiers rather than total orders.

**Business Insight:** This helps understand how restaurant availability is distributed across cuisine categories.

### 11.7 Percentage of Orders by Gold Members

```python
gold_percentage = round(
    (
        len(merged_df[merged_df['membership'] == 'Gold'])
        / len(merged_df)
    ) * 100
)

print(gold_percentage)
```

This calculates the percentage of all order records associated with Gold membership customers.

### 11.8 Restaurant Performance Analysis

The project examines selected restaurants to compare order counts and average order values.

```python
options = [
    "Grand Cafe Punjabi",
    "Grand Restaurant South Indian",
    "Ruchi Mess Multicuisine",
    "Ruchi Foods Chinese"
]

stats = (
    merged_df[merged_df['restaurant_name'].isin(options)]
    .groupby('restaurant_name')
    .agg(
        count=('order_id', 'count'),
        avg=('total_amount', 'mean')
    )
)

print(stats)
```

**Methods Used:**

- `isin()` filters selected restaurant names.
- `groupby()` groups records by restaurant.
- `agg()` calculates multiple summary metrics.
- `count` calculates the number of orders.
- `mean` calculates average order value.

### 11.9 Revenue by Membership and Cuisine

```python
membership_cuisine = (
    merged_df.groupby(['membership', 'cuisine'])['total_amount']
    .sum()
    .sort_values(ascending=False)
    .head()
)

print(membership_cuisine)
```

**Result:** The Italian cuisine and Gold membership combination was identified as the highest-revenue combination in the reported analysis.

**Business Insight:** Combining customer segmentation with cuisine-level revenue analysis helps identify valuable customer segments and product categories.

### 11.10 Highest Revenue-Generating Quarter

```python
merged_df['quarter'] = merged_df['order_date'].dt.quarter

quarterly_revenue = (
    merged_df.groupby('quarter')['total_amount']
    .sum()
)

quarterly_revenue.idxmax()
```

**Result:** Q3 (July–September) was the highest revenue-generating quarter.

**Business Insight:** Quarterly revenue analysis helps identify seasonal patterns and supports promotional planning.

---

## 📌 12. Important Pandas Techniques Used

| Technique | Explanation | Project Application |
|---|---|---|
| `read_csv()` | Reads CSV data | Loading orders |
| `json.load()` | Reads JSON data | Loading users |
| `re.compile()` | Compiles a regular expression | Extracting SQL records |
| `pd.DataFrame()` | Creates a DataFrame | Structuring extracted records |
| `pd.merge()` | Combines DataFrames | Integrating datasets |
| `groupby()` | Groups records | Revenue analysis |
| `sum()` | Calculates totals | Revenue calculation |
| `mean()` | Calculates averages | AOV analysis |
| `idxmax()` | Returns the index of the maximum value | Identifying top-performing categories |
| `idxmin()` | Returns the index of the minimum value | Identifying the smallest category |
| `nunique()` | Counts unique values | Distinct restaurant and customer counts |
| `isin()` | Filters values against a list | Selected restaurant analysis |
| `agg()` | Performs multiple aggregations | Restaurant performance |
| `sort_values()` | Sorts values | Ranking membership-cuisine combinations |
| `dt.quarter` | Extracts quarter from datetime | Quarterly revenue analysis |
| `to_csv()` | Exports a DataFrame | Saving final dataset |

---

## 📁 13. Final Dataset Export

After merging and transforming the data, the consolidated DataFrame is exported into a CSV file.

```python
merged_df.to_csv(
    'final_food_delivery_dataset.csv',
    index=False
)
```

### Output File

`final_food_delivery_dataset.csv`

The final dataset contains integrated order, customer, and restaurant information, along with engineered date and rating features.

**Why export the final dataset?**

- Reuse the processed data.
- Avoid repeating the integration process.
- Support further analysis and visualization.
- Share the consolidated dataset with other tools.

---

## 📈 14. Key Business Insights

| Analysis Area | Key Finding |
|---|---|
| Gold Membership by City | Chennai generated the highest revenue |
| Cuisine Analysis | Italian cuisine and Gold membership generated the highest combined revenue |
| High-Value Customers | More than 2,000 distinct users had total order values above ₹1,000 |
| Restaurant Ratings | The 4.6–5.0 rating range generated the highest revenue |
| Quarterly Trends | Q3 was the highest revenue-generating quarter |

### Business Recommendations

1. **Customer Retention:** Develop loyalty strategies for high-value customers.
2. **Membership Growth:** Study the spending behaviour of Gold members and identify opportunities to increase membership adoption.
3. **Cuisine Promotion:** Evaluate the performance of high-revenue cuisine and membership combinations.
4. **Restaurant Partnerships:** Identify successful restaurants and explore ways to strengthen partnerships.
5. **Seasonal Marketing:** Plan promotional campaigns around high-performing quarters.
6. **Customer Experience:** Continue monitoring restaurant ratings and customer satisfaction.

These recommendations are based on the patterns observed in the simulated dataset and should be validated with additional business information before implementation.

---

## 📁 15. Project Structure

```text
Innomatics_Research_labs_Internship-Test/
│
├── Innomatics Research lab/
│
├── Final_dataset.ipynb
│
├── analysis.py
│
└── README.md
```

### Important Files

| File | Description |
|---|---|
| `Final_dataset.ipynb` | Jupyter Notebook for the analysis |
| `analysis.py` | Python script for data loading, merging, and analytical questions |
| `README.md` | Project documentation |
| `Innomatics Research lab/` | Supporting project folder |

The analysis expects the source files `orders.csv`, `users.json`, and `restaurants.sql` to be available in the working directory when the script is executed.

---

## ⚙️ 16. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Bhuvaneshwari244/Innomatics_Research_labs_Internship-Test.git
```

### Step 2: Navigate to the Repository

```bash
cd Innomatics_Research_labs_Internship-Test
```

### Step 3: Install Required Libraries

```bash
pip install pandas jupyter notebook
```

### Step 4: Ensure the Source Files Are Available

Make sure the following input files are accessible from the working directory:

```text
orders.csv
users.json
restaurants.sql
```

### Step 5: Run the Python Script

```bash
python analysis.py
```

The script reads the input datasets, extracts restaurant information, merges the data, performs analytical calculations, and exports:

`final_food_delivery_dataset.csv`

### Step 6: Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `Final_dataset.ipynb` and execute the cells in sequence.

---

## 🎓 17. Key Learnings

Through this project, I gained practical experience in:

- Working with multiple data formats: CSV, JSON, and SQL.
- Loading and structuring data using Pandas.
- Extracting structured information from SQL text using Regular Expressions.
- Combining datasets using Left Joins.
- Understanding primary identifiers and common join columns.
- Converting string columns into datetime values.
- Performing feature engineering using date and rating information.
- Applying Pandas `groupby()`, `agg()`, `sum()`, and `mean()`.
- Analyzing revenue by customer, city, membership, cuisine, and quarter.
- Answering business questions through data analysis.
- Exporting processed datasets for future use.

---

## 🚀 18. Future Enhancements

- Add more detailed data quality checks.
- Create visualizations using Matplotlib and Seaborn.
- Develop an interactive Power BI dashboard.
- Perform monthly, weekly, and daily revenue analysis.
- Analyze customer retention and repeat-order behaviour.
- Build customer segmentation models.
- Develop revenue forecasting models.
- Automate the data integration and reporting workflow.

---

## 🏁 19. Project Outcome

Successfully completed a food delivery data analytics project by integrating three different data formats: CSV, JSON, and SQL.

The project demonstrates practical skills in Python programming, Pandas data manipulation, data integration, feature engineering, exploratory data analysis, and business-oriented analytical problem solving.

The final consolidated dataset and analytical results provide insights into customer membership, city-level revenue, cuisine performance, restaurant ratings, and quarterly trends.

---

## 👩‍💻 Author

**Bhuvaneshwari Rebba**

Data Analytics | Python | SQL | Machine Learning

**Organization:** Innomatics Research Labs

**Project:** Advanced GenAI Internship Entrance Test – Food Delivery Data Analysis

