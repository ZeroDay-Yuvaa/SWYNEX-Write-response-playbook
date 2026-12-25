import pandas as pd

df = pd.read_csv("input/practice-data.csv")

print("DATASET ANALYSIS")
print("----------------")

print("Total Records:", len(df))

print("\nSeverity Distribution:")
print(df["severity"].value_counts())

print("\nEvent Distribution:")
print(df["event"].value_counts())

print("\nAsset Distribution:")
print(df["asset"].value_counts())

print("\nHigh Severity Alerts:")
print(df[df["severity"] == "high"])
