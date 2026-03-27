
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("C:/30 days/p2/zomato_orders_100k.csv")

# Show first rows
print("First 5 rows of dataset:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())


# Most Selling Food


top_food = df.groupby("food_item")["quantity"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))
top_food.plot(kind="bar")

plt.title("Most Selling Food Items")
plt.xlabel("Food Item")
plt.ylabel("Total Quantity Sold")

plt.show()


# Top Restaurants by Revenue


top_restaurants = df.groupby("restaurant")["total_amount"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))

sns.barplot(
    x=top_restaurants.values,
    y=top_restaurants.index
)

plt.title("Top Restaurants by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Restaurant")

plt.show()


# Orders by Area


area_orders = df["area"].value_counts()

plt.figure(figsize=(8,8))

area_orders.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Orders Distribution by Area")

plt.show()


# Restaurant Rating Distribution


plt.figure(figsize=(10,6))

sns.histplot(
    df["restaurant_rating"],
    bins=10
)

plt.title("Restaurant Rating Distribution")

plt.xlabel("Rating")

plt.show()