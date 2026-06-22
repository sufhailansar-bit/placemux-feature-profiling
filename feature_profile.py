import pandas as pd

df = pd.read_csv("student_data.csv")

print("Dataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

print("\nClass Distribution")
print(df["target_hired"].value_counts())

print("\nSummary Statistics")
print(df.describe())
