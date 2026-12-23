import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("EV_Charging_Sessions.csv")


plt.figure(figsize=(8, 5))

sns.violinplot(
    x="Charger_Type",
    y="Duration_min",
    data=df,
    inner="quartile"
)


sns.stripplot(
    x="Charger_Type",
    y="Duration_min",
    data=df,
    color="black",
    jitter=True,
    size=6
)

plt.title("Charging Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (Minutes)")

plt.tight_layout()
plt.show()

print("Median Charging Duration:")
print(df.groupby("Charger_Type")["Duration_min"].median())
