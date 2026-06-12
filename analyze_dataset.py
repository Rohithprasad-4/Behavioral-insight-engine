import pandas as pd

df = pd.read_csv(
    r"C:\Users\ROHITH\Desktop\Chronis assignment\Data\Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv"
)

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nUsers:")
print(df["user_id"].nunique())

print("\nRows per User:")
print(df.groupby("user_id").size())