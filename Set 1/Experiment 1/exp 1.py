import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("EV_Charging_Sessions.csv")


hours = df["Start_Hour"]
energy = df["Energy_kWh"]

theta = np.deg2rad(hours * 15)

fig = plt.figure(figsize=(12, 5))

ax1 = fig.add_subplot(121, projection="polar")
ax1.bar(theta, energy, width=0.4)

ax1.set_title("Radial Bar Chart")
ax1.set_theta_zero_location("N")
ax1.set_theta_direction(-1)

ax2 = fig.add_subplot(122)
ax2.bar(hours, energy, color="skyblue")

ax2.set_title("Cartesian Bar Chart")
ax2.set_xlabel("Start Hour")
ax2.set_ylabel("Energy (kWh)")
ax2.grid(axis="y")

# Display both charts
plt.tight_layout()
plt.show()
