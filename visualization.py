import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("iris.csv")

# Count of each variety
df["variety"].value_counts().plot(kind="bar")

plt.title("Count of Iris Varieties")
plt.xlabel("Variety")
plt.ylabel("Count")

plt.tight_layout()

# Save graph
plt.savefig("iris_variety_chart.png")

# Show graph
plt.show()