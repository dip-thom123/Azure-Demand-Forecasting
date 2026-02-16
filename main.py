import pandas as pd
df = pd.read_csv("data/azure_demand_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month
df["Quarter"] = df["Date"].dt.quarter

print("Missing values:")
print(df.isnull().sum())

df = df.drop_duplicates()


print("\nDataset Summary:")
print(df.describe())


df.to_csv("data/azure_demand_cleaned.csv", index=False)

print("\nMilestone 1 Data Preparation Completed Successfully.")