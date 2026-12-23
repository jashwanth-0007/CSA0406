import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the dataset
df = pd.read_csv("EV_Charging_Sessions.csv")

# Extract data
hours = df["Start_Hour"]
energy = df["Energy_kWh"]

# Convert hours into angles
theta = np.deg2rad(hours * 15)

# Create two plots
fig = plt.figure(figsize=(12, 5))

# Radial bar chart
ax1 = fig.add_subplot(121, projection="polar")
ax1.bar(theta, energy, width=0.4)

ax1.set_title("Radial Bar Chart")
ax1.set_theta_zero_location("N")
ax1.set_theta_direction(-1)

# Cartesian bar chart
ax2 = fig.add_subplot(122)
ax2.bar(hours, energy, color="skyblue")

ax2.set_title("Cartesian Bar Chart")
ax2.set_xlabel("Start Hour")
ax2.set_ylabel("Energy (kWh)")
ax2.grid(axis="y")

# Display both charts
plt.tight_layout()
plt.show()
