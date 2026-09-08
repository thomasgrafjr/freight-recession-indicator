import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import grangercausalitytests

# Load cleaned data
df = pd.read_csv("data/clean_fred_data.csv", index_col="date", parse_dates=True)

# --- Part 1: Cross-correlation at different lags ---
# Positive lag = freight leads (freight from N months ago vs. IP today)
# Negative lag = freight lags (IP from N months ago vs. freight today)
lags = range(-6, 7)  # -6 to +6 months
results = []

for lag in lags:
    if lag > 0:
        # freight leads: shift freight forward
        shifted_freight = df["freight_shipments"].shift(lag)
        corr = shifted_freight.corr(df["industrial_production"])
    elif lag < 0:
        # freight lags: shift industrial production forward
        shifted_ip = df["industrial_production"].shift(-lag)
        corr = df["freight_shipments"].corr(shifted_ip)
    else:
        corr = df["freight_shipments"].corr(df["industrial_production"])

    results.append({"lag_months": lag, "correlation": corr})

results_df = pd.DataFrame(results)
print("Cross-correlation by lag (positive = freight leads IP):")
print(results_df.to_string(index=False))
results_df.to_csv("outputs/lag_correlation_results.csv", index=False)

# --- Part 2: Granger causality test ---
# Tests whether past values of freight help predict industrial production,
# beyond what industrial production's own past values already explain.
print("\n--- Granger Causality Test: Does freight_shipments Granger-cause industrial_production? ---")
gc_data = df[["industrial_production", "freight_shipments"]].dropna()
gc_result = grangercausalitytests(gc_data, maxlag=6)

print("\nSummary (F-test p-values by lag):")
for lag in range(1, 7):
    f_test = gc_result[lag][0]["ssr_ftest"]
    f_stat, p_value = f_test[0], f_test[1]
    significant = "significant" if p_value < 0.05 else "not significant"
    print(f"Lag {lag}: F-stat={f_stat:.3f}, p-value={p_value:.4f} ({significant})")