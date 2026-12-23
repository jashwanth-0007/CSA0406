import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the dataset
df = pd.read_csv("EV_Charging_Sessions.csv")

# Create violin plot
plt.figure(figsize=(8, 5))

sns.violinplot(
    x="Charger_Type",
    y="Duration_min",
    data=df,
    inner="quartile"
)

# Overlay individual data points
sns.stripplot(
    x="Charger_Type",
    y="Duration_min",
    data=df,
    color="black",
    jitter=True,
    size=6
)

# Add title and labels
plt.title("Charging Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (Minutes)")

plt.tight_layout()
plt.show()

# Calculate median duration
print("Median Charging Duration:")
print(df.groupby("Charger_Type")["Duration_min"].median())
