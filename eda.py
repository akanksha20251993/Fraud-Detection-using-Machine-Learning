import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\gakan\Desktop\fraud-detection-ml\data\creditcard.csv")

# Basic info
print("Shape of dataset:", df.shape)
print("\nClass distribution:")
print(df["Class"].value_counts())

# Plot class distribution
df["Class"].value_counts().plot(kind="bar")
plt.title("Class Distribution")
plt.xlabel("Class")
plt.ylabel("Count")
plt.show()

# Summary statistics
print("\nSummary statistics:")
print(df.describe())



