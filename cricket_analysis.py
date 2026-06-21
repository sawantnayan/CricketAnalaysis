import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cricket_data.csv")

print(df.head())

print("Total Runs:",df["Runs"].sum())

player_runs = df.groupby("PlayerName")["Runs"].sum()

player_runs.plot(kind="bar")

plt.title("Player Runs Analysis")
plt.xlabel("PlayerName")
plt.ylabel("Runs")

plt.show()