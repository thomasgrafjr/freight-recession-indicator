import pandas as pd

# Load raw data
df = pd.read_csv("data/raw_fred_data.csv", index_col="date", parse_dates=True)

# Restrict to dates where both freight and industrial production have data
df = df.dropna(subset=["freight_shipments", "industrial_production"])

# Recession indicator should already be complete for this range, but just in case:
df["recession"] = df["recession"].ffill()
df = df.dropna()

# Save cleaned version
df.to_csv("data/clean_fred_data.csv")
print(f"Cleaned data: {len(df)} rows, from {df.index.min()} to {df.index.max()}")
print(df.head())
print(df.tail())
print(f"\nRecession months in sample: {int(df['recession'].sum())} of {len(df)} months")