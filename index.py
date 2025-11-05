import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("Cementaries.csv")

# Display the first few rows
print("Preview of the dataset:")
print(df.head())

total_by_Available = df.groupby("Name")["Amount"].sum().sort_values()
plt.figure(figsize=(8,5))
total_by_Available.plot(kind="barh", color="skyblue")
plt.title("Total Amount by Cemetaries")
plt.xlabel("Amount")
plt.ylabel("Name")
plt.grid(axis="x", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()