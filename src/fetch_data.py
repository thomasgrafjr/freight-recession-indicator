import os
from dotenv import load_dotenv
from fredapi import Fred
import pandas as pd

# Load API key from .env
load_dotenv()
api_key = os.getenv("FRED_API_KEY")

if not api_key:
    raise ValueError("FRED_API_KEY not found. Check your .env file.")

fred = Fred(api_key=api_key)

# Series to pull:
# FRGSHPUSM649NCIS = Cass Freight Index: Shipments (monthly)
# INDPRO           = Industrial Production Index (monthly)
# USREC            = NBER recession indicator (monthly)
series_ids = {
    "freight_shipments": "FRGSHPUSM649NCIS",
    "industrial_production": "INDPRO",
    "recession": "USREC"
}

data = {}
for name, series_id in series_ids.items():
    print(f"Fetching {series_id}...")
    data[name] = fred.get_series(series_id)

# Combine into a single DataFrame
df = pd.DataFrame(data)
df.index.name = "date"

# Save raw data
df.to_csv("data/raw_fred_data.csv")
print(f"Saved {len(df)} rows to data/raw_fred_data.csv")
print(df.tail(10))