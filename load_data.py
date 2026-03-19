import pandas as pd

df = pd.read_csv("data/creditcard.csv")
print(df.head())
print(df.shape)
print(df["Class"].value_counts())
import pandas as pd

df = pd.read_csv(r"C:\Users\gakan\Desktop\fraud-detection-ml\data\creditcard.csv")
print(df.head())
print(df.shape)
print(df["Class"].value_counts())
