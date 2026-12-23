import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("EV_Charging_Sessions.csv")

# Calculate cost per kWh
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]

# Calculate average cost per kWh for each city
city_cost = df.groupby("Station_City")["Cost_per_kWh"].mean()

# Sort from highest to lowest
city_cost = city_cost.sort_values(ascending=False)

# Create Cleveland dot plot
plt.figure(figsize=(8, 5))

plt.scatter(city_cost.values, city_cost.index, s=100)

# Add labels and title
plt.title("Average Cost per kWh by Station City")
plt.xlabel("Average Cost per kWh (Rs)")
plt.ylabel("Station City")
plt.grid(axis="x", linestyle="--", alpha=0.5)

# Display values
for i, value in enumerate(city_cost.values):
    plt.text(value + 0.05, i, f"Rs {value:.2f}")

plt.tight_layout()
plt.show()

# Print calculated values
print("Average Cost per kWh by City:")
print(city_cost.round(2))
