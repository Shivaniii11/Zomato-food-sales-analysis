import pandas as pd
df = pd.read_csv(r"C:\30 days\p2\zomato_orders_perfect_100k.csv")


# Preview dataset
print("First 5 rows of the dataset:")
print(df.head())   # shows first 5 rows of data to quickly inspect structure
print("\n")


# Dataset information
print("Dataset information (columns, data types, null values):")
print(df.info())   # shows summary like column types and non-null values
print("\n")


# Column names
print("Column names in the dataset:")
print(df.columns)
print("\n")


# Statistical summary
print("Statistical summary of numeric columns:")
print(df.describe())   # gives count, mean, min, max etc.
print("\n")


# Remove duplicate rows
print("Removing duplicate rows...")
df = df.drop_duplicates()
print("Duplicates removed\n")


# Remove missing values
print("Removing rows with missing values...")
df = df.dropna()
print("Missing values removed\n")


# Create new column total_amount
print("Creating new column: total_amount = price * quantity")
df['total_amount'] = df['price'] * df['quantity']
print("Column created successfully\n")


# Most ordered food items
print("Top ordered food items (by quantity):")
print(df.groupby("food_item")["quantity"].sum().sort_values(ascending=False))
print("\n")


# Highest revenue generating restaurants
print("Restaurants generating highest revenue:")
print(df.groupby("restaurant")["total_amount"].sum().sort_values(ascending=False))
print("\n")


# Areas with most orders
print("Areas with highest number of orders:")
print(df.groupby("area")["order_id"].count().sort_values(ascending=False))
print("\n")


# Best rated restaurants
print("Average rating of restaurants:")
print(df.groupby("restaurant")["restaurant_rating"].mean().sort_values(ascending=False))
print("\n")